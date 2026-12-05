# Workshop 05: Machine Learning for IDS (KDD Cup 1999)

Dataset: a personalised random sample of 61,872 records from the KDD Cup 1999 10 percent file (kddcup.data_10_percent_corrected.csv). The sample size is the last five digits of student number 2461872. Source: http://kdd.ics.uci.edu/databases/kddcup99/kddcup99.html.

## 1. Observations

Q1. Class counts in the personalised sample. The counts are lower than in the full file because the personalised dataset is a random sample of 61,872 of its 494,021 rows, so each class shrinks roughly in proportion and the rarest classes can be missed. Before de-duplication, each class keeps roughly its full-data share: normal is 19.7% in both, and smurf is 57.0% in the sample against 56.8% in the full file. Rare classes have very few rows: spy, perl, multihop and phf are absent, and rootkit, imap, land and buffer_overflow have two rows each. The sample has many duplicate rows (38,623 of 61,872).

Q2. Effect of label encoding. protocol_type, service, flag and connection changed from text to integer codes (int32). LabelEncoder assigns integer codes in alphabetical order, which implies an order the categories do not have, so the text columns were one-hot encoded instead.

## 2. Preprocessing and feature engineering

- Removed exact duplicates from the personalised sample, keeping 23,249 rows.
- Dropped the constant columns num_outbound_cmds and is_host_login.
- Added bytes_ratio = src_bytes / (dst_bytes + 1).
- Target is is_attack (binary). Stratified 70/30 split: 16,274 training rows and 6,975 test rows, with 50.5% attacks in each.
- Text columns protocol_type, service and flag were one-hot encoded and numeric columns standard-scaled, both fitted on training data only inside the model pipeline.

## 3. Models compared (default settings, no hyper-parameter search)

| Model | Accuracy | Precision | Recall | ROC-AUC |
| --- | --- | --- | --- | --- |
| Random Forest | 99.87% | 0.999 | 0.998 | 0.99999 |
| XGBoost | 99.89% | 1.000 | 0.998 | 0.99999 |
| Logistic Regression | 99.56% | 0.997 | 0.995 | 0.99927 |

XGBoost has the highest accuracy and ROC-AUC, with Random Forest and Logistic Regression close behind. Random Forest missed about 2 in 1,000 test-set attacks. Because the test set comes from the same sample, the scores show the models can learn this data, not that they would detect new attacks.

![Confusion matrices for the three models](screenshots/W5_02.png)

Figure 1: Confusion matrices for the three models.

![ROC curves on the test data](screenshots/W5_03.png)

Figure 2: ROC curves on the test data.

## 4. Feature importance (Random Forest, top 15)

![Random Forest feature importance](screenshots/W5_04.png)

Figure 3: Random Forest feature importance.

The most important features are src_bytes, same_srv_rate, diff_srv_rate, count and service_private. These describe connection volume, byte counts and service reuse, which fits the flood-type attacks that dominate the data. Low-byte attack classes were not examined separately, so their performance is untested.

## 5. Feature selection with RFE (15 features)

Eleven of the 15 RFE-selected features also appear in the importance top 15, including src_bytes, count, flag_SF and service_private. RFE added service_http, hot, srv_serror_rate and dst_host_same_src_port_rate.

## 6. Reflection

Runtime was not measured. KDD Cup 99 is based on simulated 1998 network traffic and has many duplicate records (Tavallaee et al., 2009), so high accuracy says little about modern traffic. Arp et al. (2022) show that common evaluation pitfalls can give unrealistic performance. Sommer and Paxson (2010) discuss the difficulty of machine learning for intrusion detection. A production IDS would need recent data, a time-based split and tuning.

## 7. Files

Personalised dataset: data/UmarTolibov_61872.csv. Notebooks: notebooks/01_eda.ipynb, notebooks/02_preprocessing.ipynb and notebooks/03_kdd_experiment.ipynb, with the pipeline code in notebooks/ids_pipeline.py.

## References

Arp, D. et al. (2022) 'Dos and Don'ts of Machine Learning in Computer Security', in 31st USENIX Security Symposium. Boston, MA: USENIX Association, pp. 3971–3988. Available at: https://www.usenix.org/conference/usenixsecurity22/presentation/arp.

Sommer, R. and Paxson, V. (2010) 'Outside the closed world: on using machine learning for network intrusion detection', in 2010 IEEE Symposium on Security and Privacy. pp. 305–316. doi: 10.1109/SP.2010.25.

Tavallaee, M., Bagheri, E., Lu, W. and Ghorbani, A.A. (2009) 'A detailed analysis of the KDD CUP 99 data set', in *2009 IEEE Symposium on Computational Intelligence for Security and Defense Applications (CISDA)*. doi: 10.1109/CISDA.2009.5356528.
