# Workshop 05: Machine Learning for IDS (KDD Cup 1999)

Dataset: personalised sample of 61,872 records drawn at random from kddcup.data_10_percent_corrected.csv, using student number 2461872 (last five digits 61872) as the seed. Exact duplicates were removed, leaving 23,249 rows. Target: is_attack (1 = attack, 0 = normal). Train/test split 70/30, stratified.

## 1. Observations

Q1. Why do the connection counts differ from the full dataset? The personalised sample is a random draw, so each class keeps roughly its share of the full data. smurf and neptune dominate, and normal is about 20%. Rare classes get very few rows: spy, perl, multihop and phf are absent, and rootkit, imap, land and buffer_overflow have two rows each. The sample also contains many duplicate rows (38,623 of 61,872), which is why de-duplication was applied.

Q2. What changed after label encoding? protocol_type, service, flag and connection changed from text to integer codes (int32). LabelEncoder assigns codes in alphabetical order, so the codes carry no real meaning (for example, icmp is not "less than" tcp). This is why the text columns are one-hot encoded for the models instead of being used as codes.

## 2. Preprocessing and feature engineering

- Removed exact duplicates from the personalised sample, keeping 23,249 rows.
- Dropped constant columns num_outbound_cmds and is_host_login.
- Added bytes_ratio = src_bytes / (dst_bytes + 1).
- Target is_attack (binary). Stratified 70/30 split: 16,274 training rows and 6,975 test rows, with 50.5% attacks in each.
- Text columns protocol_type, service, flag: one-hot encoded. Numeric columns: standard scaling, fitted on the training data only. All encoders are fitted inside the model pipeline, so test data never influences the training transforms.

## 3. Models compared (default settings, no hyper-parameter search)

| Model | Accuracy | Precision | Recall | ROC-AUC |
| --- | --- | --- | --- | --- |
| Random Forest | 99.87% | 0.999 | 0.998 | 0.99999 |
| XGBoost | 99.89% | 1.000 | 0.998 | 0.99999 |
| Logistic Regression | 99.56% | 0.997 | 0.995 | 0.99927 |

All three models separate normal and attack traffic well on this sample. XGBoost has the highest accuracy and ROC-AUC, and Random Forest is almost as good. Logistic Regression is slightly behind, so the signal is largely linear. Random Forest missed about 2 in 1,000 attacks in the test set. Because the test set comes from the same sample, these scores show the models can learn this data, not that they would detect new attacks.

![Confusion matrices for the three models](screenshots/W5_02.png)

![ROC curves on the test data](screenshots/W5_03.png)

## 4. Feature importance (Random Forest, top 15)

![Random Forest feature importance](screenshots/W5_04.png)

Most important: src_bytes, same_srv_rate, diff_srv_rate, count and service_private. These describe connection volume, byte counts and how often services are reused, which fits flood-type attacks such as smurf and neptune dominating the data. An IDS built on them would flag floods well, but could struggle with attacks that send few bytes.

## 5. Feature selection with RFE (15 features)

RFE selected 15 features. Eleven of them also appear in the importance top 15, including src_bytes, count, flag_SF and service_private. RFE added service_http, hot, srv_serror_rate and dst_host_same_src_port_rate, so the two methods broadly agree on what matters.

## 6. Reflection

The approach is fast and easy to explain, and feature importance gives an analyst a reason for each result. Its limits are clear from the data. KDD Cup 99 is old, partly synthetic and heavily duplicated, so high accuracy says little about modern traffic. A production IDS would need recent data, a split by time rather than at random, and tuning.

## 7. Files

Personalised dataset: UmarTolibov_61872.csv. Notebooks: 02_preprocessing.ipynb and 03_kdd_experiment.ipynb. Plots are in the screenshots folder. Tables are saved as CSV in results/.
