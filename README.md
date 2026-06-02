# ML-Powered Gmail Spam Classifier

A cross-platform Python implementation of an automated email spam filtering pipeline. This project connects to your Gmail account using IMAP, downloads email datasets to train a custom Multinomial Naive Bayes classifier, and processes live unread emails to automatically move spam messages out of your inbox.

---

## Features

* **Data Fetching:** Automatically downloads and archives real email text directly from your specified Gmail folders.
* **Text Preprocessing:** Cleans raw HTML/CSS boilerplate and filters custom stop words using `BeautifulSoup`, `NLTK`, and `SpaCy`.
* **Machine Learning Pipeline:** Extracts text features using TF-IDF vectorization and trains a Multinomial Naive Bayes classification model.
* **Live Filtering:** Scans unread messages in real-time, predicts their category, and automatically routes spam into the `[Gmail]/Spam` folder.
* **Detailed Logging:** Generates unique tracking files for every automated live classification run inside a local directory.

---

## Project Structure

```text
EmailClassifier/
│
├── data/               # Automatically generated email training data
│   ├── spam/           # Downloaded spam text files
│   └── inbox/          # Downloaded legitimate text files
│
├── model/              # Saved machine learning assets
│   ├── naive_bayes.sav # Trained Naive Bayes model
│   └── tf_idf.sav      # Fit TF-IDF Vectorizer
│
├── logs/               # Generated session tracking logs
│
├── gmail.py            # Core Gmail connection and parsing wrapper
├── helper_functions.py # Cross-platform data handling and NLP utilities
├── download_emails.py  # Dataset builder utility
├── train.py            # Machine learning model training script
└── classify.py         # Production script for live filtering
