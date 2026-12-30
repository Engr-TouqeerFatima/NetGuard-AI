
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

## 📸 Application Screenshots

Explore the NetGuard AI interface, dataset processing, feature selection, Random Forest model, and prediction results.

### 1. NetGuard AI Homepage
![NetGuard AI Homepage](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/01-netguard-homepage.png)

### 2. Dataset Classification
![Dataset Classification](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/02-dataset-classification.png)

### 3. Prediction Results
![Prediction Results](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/03-prediction-results.png)

### 4. Model Analysis
![Model Analysis](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/04-model-analysis.png)

### 5. Performance Visualization
![Performance Visualization](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/05-performance-visualization.png)

### 6. Feature Selection
![Feature Selection](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/06-feature-selection.png)

### 7. Application Interface
![Application Interface](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/07-application-interface.png)

### 8. Model Training
![Model Training](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/08-model-training.png)

### 9. Project Overview
![Project Overview](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/09-project-overview.png)

### 10. Random Forest Model
![Random Forest Model](https://raw.githubusercontent.com/Engr-TouqeerFatima/NetGuard-AI/main/screenshots/10-random-forest-model.png)






## Research Scope

The project explores machine learning applications in network intrusion detection using the historical KDD Cup 1999 benchmark dataset. It is an educational research prototype, not a production-grade security monitoring solution.


## Author

**Touqeer Fatima Langah**  
Software Engineer | Data Processing Officer (BS-16)

GitHub: [@Engr-TouqeerFatima](https://github.com/Engr-TouqeerFatima)
