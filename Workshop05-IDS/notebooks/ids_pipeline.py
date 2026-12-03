"""Tuning and evaluation routines for the intrusion-detection notebooks.

Data choices (which columns are categorical, which is the label, what to drop) are made in the
notebooks and passed in here, so nothing in this file depends on a particular dataset layout.
"""
import numpy as np
import pandas as pd
from catboost import CatBoostClassifier
from lightgbm import LGBMClassifier
from scipy.stats import loguniform, randint, uniform
from sklearn.base import BaseEstimator, TransformerMixin, clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, average_precision_score, confusion_matrix, f1_score,
                             precision_recall_curve, precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from xgboost import XGBClassifier

CV_FOLDS = 5
SEARCH_ITER = 25
RARE_SHARE = 0.001        # categories below this share of training rows are merged into one group
ONE_HOT_MAX_LEVELS = 15   # categorical columns with more levels get the rare-group step first


class RareLevelGrouper(BaseEstimator, TransformerMixin):
    """Merges categories rarer than `min_share` (in the training data) into one '__rare__' level."""

    RARE = "__rare__"

    def __init__(self, min_share=RARE_SHARE):
        self.min_share = min_share

    def fit(self, X, y=None):
        X = pd.DataFrame(X)
        self.keep_ = {}
        for c in X.columns:
            shares = X[c].value_counts(normalize=True)
            self.keep_[c] = set(shares[shares >= self.min_share].index)
        return self

    def transform(self, X):
        X = pd.DataFrame(X).copy()
        for c in X.columns:
            X[c] = X[c].where(X[c].isin(self.keep_[c]), self.RARE)
        return X.to_numpy(dtype=object)

    def get_feature_names_out(self, input_features=None):
        return np.asarray(input_features, dtype=object)


def categorical_plan(train, cat_cols):
    plan = {}
    for c in cat_cols:
        n = int(train[c].nunique())
        plan[c] = {"levels": n,
                   "encoding": "one-hot" if n <= ONE_HOT_MAX_LEVELS else "rare-group + one-hot"}
    return plan


def build_preprocessor(train, num_cols, cat_cols):
    """Column lists are decided from the training frame. Transformers are fitted inside each pipeline."""
    plan = categorical_plan(train, cat_cols)
    log_cols = [c for c in num_cols if train[c].min() >= 0 and train[c].skew() > 2]
    rest = [c for c in num_cols if c not in log_cols]
    transformers = [
        ("log", make_pipeline(FunctionTransformer(np.log1p, feature_names_out="one-to-one"),
                              StandardScaler()), log_cols),
        ("num", StandardScaler(), rest),
    ]
    for c in cat_cols:
        steps = [OneHotEncoder(handle_unknown="ignore")]
        if plan[c]["encoding"] != "one-hot":
            steps = [RareLevelGrouper()] + steps
        transformers.append((f"cat_{c}", make_pipeline(*steps), [c]))
    return ColumnTransformer(transformers, remainder="drop", verbose_feature_names_out=True), plan, log_cols


def get_models(seed, catboost_max_iter=800):
    """{name: (estimator, search space)}. Search keys use the 'clf__' pipeline prefix."""
    return {
        "RandomForest": (
            RandomForestClassifier(random_state=seed, n_jobs=-1),
            {"n_estimators": randint(200, 600), "max_depth": [None, 10, 20, 30],
             "min_samples_leaf": randint(1, 10), "max_features": ["sqrt", "log2", 0.5],
             "class_weight": [None, "balanced"]},
        ),
        "XGBoost": (
            XGBClassifier(random_state=seed, n_jobs=-1, tree_method="hist", eval_metric="logloss"),
            {"n_estimators": randint(200, 800), "max_depth": randint(3, 10),
             "learning_rate": loguniform(0.01, 0.3), "subsample": uniform(0.6, 0.4),
             "colsample_bytree": uniform(0.6, 0.4), "min_child_weight": randint(1, 10),
             "reg_lambda": loguniform(0.1, 10)},
        ),
        "LightGBM": (
            LGBMClassifier(random_state=seed, n_jobs=-1, verbose=-1),
            {"n_estimators": randint(200, 800), "num_leaves": randint(15, 127),
             "learning_rate": loguniform(0.01, 0.3), "min_child_samples": randint(5, 60),
             "subsample": uniform(0.6, 0.4), "colsample_bytree": uniform(0.6, 0.4),
             "reg_lambda": loguniform(0.01, 10)},
        ),
        "CatBoost": (
            CatBoostClassifier(random_seed=seed, verbose=0, allow_writing_files=False, thread_count=-1),
            {"iterations": randint(min(300, catboost_max_iter // 2), catboost_max_iter),
             "depth": randint(4, 10), "learning_rate": loguniform(0.02, 0.3),
             "l2_leaf_reg": loguniform(1, 10)},
        ),
    }


def tune(estimator, space, X_tr, y_tr, num_cols, cat_cols, seed, n_iter=SEARCH_ITER, search_jobs=-1):
    pre, _, _ = build_preprocessor(X_tr, num_cols, cat_cols)
    search = RandomizedSearchCV(
        Pipeline([("pre", pre), ("clf", estimator)]),
        param_distributions={f"clf__{k}": v for k, v in space.items()},
        n_iter=n_iter, scoring="roc_auc",
        cv=StratifiedKFold(n_splits=CV_FOLDS, shuffle=True, random_state=seed),
        random_state=seed, n_jobs=search_jobs, refit=True,
    )
    search.fit(X_tr, y_tr)
    return search


def cv_auc_summary(search):
    i = search.best_index_
    folds = [search.cv_results_[f"split{k}_test_score"][i] for k in range(CV_FOLDS)]
    return float(np.mean(folds)), float(np.std(folds))


def oof_probabilities(estimator, X, y, seed):
    """Out-of-fold probabilities on training data, used only to choose the threshold."""
    cv = StratifiedKFold(n_splits=CV_FOLDS, shuffle=True, random_state=seed + 1)
    return cross_val_predict(estimator, X, y, cv=cv, method="predict_proba")[:, 1]


def choose_threshold(y_true, proba, min_precision):
    """Highest-recall threshold whose precision is at least min_precision; None if none exists."""
    precision, recall, thresholds = precision_recall_curve(y_true, proba)
    precision, recall = precision[:-1], recall[:-1]
    ok = precision >= min_precision
    if not ok.any():
        return None
    cand = pd.DataFrame({"thr": thresholds, "recall": recall})[ok]
    return float(cand[cand["recall"] == cand["recall"].max()]["thr"].max())


def binary_metrics(y_true, proba, threshold=0.5):
    pred = (proba >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    return {
        "threshold": threshold,
        "roc_auc": roc_auc_score(y_true, proba),
        "pr_auc": average_precision_score(y_true, proba),
        "accuracy": accuracy_score(y_true, pred),
        "precision": precision_score(y_true, pred, zero_division=0),
        "recall": recall_score(y_true, pred),
        "specificity": tn / (tn + fp),
        "f1": f1_score(y_true, pred),
        "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp),
    }


def fit_and_evaluate(X_tr, y_tr, X_te, y_te, cat_cols, seed, min_precision=0.99,
                     n_iter=SEARCH_ITER, search_jobs=-1, catboost_max_iter=800):
    """Tune each model on training data only, then score the test data once.

    Returns (results table, test probabilities, fitted searches, confusion counts).
    """
    num_cols = [c for c in X_tr.columns if c not in cat_cols]
    rows, probas, searches, cms = [], {}, {}, {}
    for name, (est, space) in get_models(seed, catboost_max_iter).items():
        search = tune(est, space, X_tr, y_tr, num_cols, cat_cols, seed, n_iter, search_jobs)
        searches[name] = search
        cv_mean, cv_std = cv_auc_summary(search)
        best = search.best_estimator_
        thr = choose_threshold(y_tr, oof_probabilities(clone(best), X_tr, y_tr, seed), min_precision)
        proba = best.predict_proba(X_te)[:, 1]
        probas[name] = proba
        m50 = binary_metrics(y_te, proba, 0.5)
        row = {"model": name, "cv_roc_auc_mean": cv_mean, "cv_roc_auc_std": cv_std,
               "test_roc_auc": m50["roc_auc"], "test_pr_auc": m50["pr_auc"], "threshold": thr}
        for k in ["precision", "recall", "f1", "specificity"]:
            row[f"{k}@0.5"] = m50[k]
        cms[f"{name} @0.5"] = {k: m50[k] for k in ["tn", "fp", "fn", "tp"]}
        if thr is not None:
            mt = binary_metrics(y_te, proba, thr)
            for k in ["precision", "recall", "f1", "specificity"]:
                row[f"{k}@thr"] = mt[k]
            cms[f"{name} @thr"] = {k: mt[k] for k in ["tn", "fp", "fn", "tp"]}
        rows.append(row)
    table = pd.DataFrame(rows).set_index("model").sort_values("cv_roc_auc_mean", ascending=False)
    return table, probas, searches, cms
