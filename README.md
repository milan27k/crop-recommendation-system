# 🌱 Krishi — ML-Powered Crop Recommendation System

Krishi is a Machine Learning-based crop recommendation system that recommends suitable crops based on soil and environmental conditions.

The application takes seven important agricultural parameters as input:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

The trained Machine Learning model analyzes these conditions and provides the **Top 3 recommended crops** through an interactive Streamlit web application.

---

## 🎯 Project Objective

Choosing a suitable crop depends on several factors such as soil nutrients, soil pH, temperature, humidity, and rainfall.

The objective of Krishi is to build a data-driven Machine Learning system that can learn patterns from agricultural data and recommend suitable crops based on the given conditions.

This project demonstrates a complete Machine Learning workflow, from data exploration and preprocessing to model training, evaluation, and deployment.

---

## ✨ Features

- 🌱 Crop recommendation
- 🧹 Missing-value handling using KNN Imputation
- 🌳 Random Forest classification
- 📊 Exploratory Data Analysis (EDA)
- 🔄 Cross-validation
- ⚙️ Hyperparameter tuning
- 📈 Model evaluation
- 🔍 Feature importance analysis
- 📉 Confusion matrix
- 🥇 Top 3 crop recommendations
- 🖥️ Interactive Streamlit interface
- 💾 Saved Machine Learning pipeline using Joblib

---

## 📊 Dataset

The project uses a crop recommendation dataset containing soil and environmental conditions for different crops.

The dataset contains:

- **2,200 observations**
- **22 crop classes**
- **100 observations per crop**

The target variable is the crop name.

### Dataset Features

| Feature | Description |
|---|---|
| `N` | Nitrogen content in soil |
| `P` | Phosphorus content in soil |
| `K` | Potassium content in soil |
| `temperature` | Temperature in °C |
| `humidity` | Relative humidity |
| `ph` | Soil pH |
| `rainfall` | Rainfall in mm |
| `label` | Recommended crop / target |

---

# 🔄 Machine Learning Workflow

The project follows a complete Machine Learning workflow:

```text
Dataset
   ↓
Exploratory Data Analysis
   ↓
Data Cleaning
   ↓
Missing Value Handling
   ↓
KNN Imputation
   ↓
Train-Test Split
   ↓
Model Training
   ↓
Model Comparison
   ↓
Cross-Validation
   ↓
Hyperparameter Tuning
   ↓
Random Forest Selection
   ↓
Feature Importance
   ↓
Confusion Matrix
   ↓
Final Model
   ↓
Streamlit Application

🛠️ Technology Stack
Programming Language
Python
Machine Learning
Scikit-learn
Random Forest
KNN Imputer
Decision Tree
Gradient Boosting
Data Processing
Pandas
NumPy
Visualization
Matplotlib
Seaborn
Model Saving
Joblib
Web Application
Streamlit

📁 Project Structure
Krishi/
│
├── app.py
├── crop_recommendation_model.pkl
├── requirements.txt
├── README.md

🔍 Feature Importance

Feature importance was used to understand which input features contributed most to the Random Forest's predictions.

The observed feature importance was approximately:

Feature	Importance
Rainfall	0.223
Humidity	0.213
K	0.164
P	0.160
N	0.104
Temperature	0.072
pH	0.063

Rainfall and humidity were among the most important features, followed by potassium and phosphorus.
