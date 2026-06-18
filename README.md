Drug Therapeutic Class Prediction System

Project Overview

The Drug Therapeutic Class Prediction System is a Machine Learning project that predicts the **ATC Level-2 Therapeutic Class (`niveau_2`)** of a drug based on its classification features.

The project uses the Drug Classification Dataset from Kaggle and applies multiple machine learning algorithms to classify drugs into their therapeutic categories. A Streamlit web application is developed to provide an interactive interface for real-time predictions.

---

Objective

The main objective of this project is to develop a machine learning model that can accurately predict the therapeutic class of a drug using its ATC classification information and related features.

The project compares different classification algorithms and identifies the best-performing model based on evaluation metrics.

---

Dataset Information

**Dataset Source:**
https://www.kaggle.com/datasets/harrachimustapha/drug-classification-dataset

Dataset Features

* id
* DCI (Drug Name)
* ATC Code
* initiale_ATC
* Name_Length
* niveau_3
* niveau_4
* initiale_DCI
* Longueur_ATC

Dataset Statistics

* Total Records: 14,450
* Features: 9
* Target Classes: Multiple Therapeutic Categories

---

Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Joblib
* Streamlit

---

Machine Learning Algorithms

The following classification algorithms were implemented and compared:

1. K-Nearest Neighbors (KNN)
2. Decision Tree Classifier
3. Random Forest Classifier

---

Evaluation Metrics

The models were evaluated using:

* Accuracy
* Precision
* Recall
* F1-Score

The classifier with the highest accuracy was selected as the final model.

---

Streamlit Web Application

The project includes a Streamlit-based web application where users can:

* Enter drug information
* Predict therapeutic class
* View classification results instantly

---
 project Structure

```text
Drug-Therapeutic-Class-Prediction/
│
├── dataset/
│   ├── ATC.csv
│   └── therapie.csv
│
├── models/
│   ├── drugRF.joblib
│   └── encoders.joblib
│
├── notebooks/
│   └── Drug_Classification.ipynb
│
├── app.py
├── requirements.txt
├── README.md
└── screenshots/
```

---

Sample Prediction

**Input**

* Drug Name: Paracetamol
* ATC Code: N02BE01

**Output**

* Predicted Therapeutic Class: N02
* Category: Analgesics (Pain Relievers)

---

Learning Outcomes

Through this project, the following concepts were explored:

* Data Preprocessing
* Label Encoding
* Feature Engineering
* Classification Algorithms
* Model Evaluation
* Model Deployment using Streamlit
* Healthcare Data Analytics

---

Author

HASHIL

Machine Learning | Data Science | Python Developer

---

Future Improvements

* Improve prediction accuracy using advanced ensemble models.
* Add explainable AI features for prediction interpretation.
* Deploy the application on Streamlit Cloud.
* Support prediction for unseen drug names and ATC codes.
