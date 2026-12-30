
# NetGuard AI
### Machine Learning-Based Network Intrusion Detection System

NetGuard AI is a Python-based cybersecurity project that applies supervised machine learning to classify network traffic as **Normal** or **Attack**. It integrates a Random Forest classifier with an interactive Streamlit dashboard for network traffic analysis and prediction.

## Key Specifications

| Component | Implementation |
|---|---|
| Dataset | KDD Cup 1999 |
| Algorithm | Random Forest Classifier |
| Learning Type | Supervised Learning |
| Selected Features | 31 |
| Decision Trees | 100 |
| Classification | Binary |
| Classes | Normal (0), Attack (1) |
| Interface | Streamlit |
| Language | Python |

## Core Features

- Network traffic preprocessing and feature analysis.
- Classification using a trained Random Forest model.
- Documentation of 31 selected network features.
- Interactive CSV upload and traffic prediction.
- Normal and attack traffic analytics with visualisations.
- Downloadable prediction results and feature dictionary.
- Integrated project knowledge section covering the dataset, algorithm, and classification methodology.

## Technology Stack

Python · Pandas · NumPy · Scikit-learn · Joblib · Matplotlib · Streamlit

## Repository Structure

```text
NetGuard-AI/
├── NetGuard_AI_Intrusion_Detection.ipynb
├── app.py
├── netguard_model.pkl
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Run Locally

```bash
git clone https://github.com/Engr-TouqeerFatima/NetGuard-AI.git
cd NetGuard-AI
pip install -r requirements.txt
streamlit run app.py
```

## 📸 Project Screenshots

### 01. NetGuard AI Homepage
![NetGuard AI Homepage](screenshots/01-netguard-homepage.png)

### 02. Project Overview
![Project Overview](screenshots/02-project-overview.png)

### 03. 31 Selected Features
![Feature Selection](screenshots/03-31-feature-selection.png)

### 04. Data Classification
![Data Classification](screenshots/04-data-classification.png)

### 05. Random Forest Model
![Random Forest Model](screenshots/05-random-forest-model.png)

### 06. Model Training
![Model Training](screenshots/06-model-training.png)

### 07. Prediction Results
![Prediction Results](screenshots/07-prediction-results.png)

### 08. Traffic Analysis
![Traffic Analysis](screenshots/08-analysis-results.png)

### 09. Visualization Chart
![Visualization Chart](screenshots/09-visualization-chart.png)

### 10. Additional Preview
![Additional Preview](screenshots/10-additional-preview.png)














## Research Scope

The project explores machine learning applications in network intrusion detection using the historical KDD Cup 1999 benchmark dataset. It is an educational research prototype, not a production-grade security monitoring solution.


## Author

**Touqeer Fatima Langah**  
Software Engineer | Data Processing Officer (BS-16)

GitHub: [@Engr-TouqeerFatima](https://github.com/Engr-TouqeerFatima)
