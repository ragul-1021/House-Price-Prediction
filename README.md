# 🏠 House Price Prediction using Machine Learning

A machine learning project that predicts house prices based on various property features such as area, number of bedrooms, bathrooms, parking spaces, and furnishing status. This project demonstrates the complete machine learning pipeline, including data preprocessing, feature engineering, model training, evaluation, and prediction.

---

## 📌 Project Overview

The objective of this project is to build a regression model capable of estimating house prices using historical housing data. The project covers every stage of a typical machine learning workflow, from data preparation to model evaluation.

---

## 🚀 Features

* Data preprocessing and cleaning
* Handling missing values
* Encoding categorical variables
* Train-test data splitting
* Linear Regression model training
* Model performance evaluation
* House price prediction on unseen data

---

## 📂 Project Structure

```text
house-price-prediction/
│
├── data/
│   └── housing.csv
│
├── notebooks/
│   └── EDA.ipynb
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   └── predict.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

The dataset contains information about residential properties and their selling prices.

### Features

* Lot Area
* Overall Quality
* Overall Condition
* Year Built
* Number of Bedrooms
* Number of Bathrooms
* Garage Capacity
* Living Area
* Neighborhood
* House Style
* Exterior Features
* Other property-related attributes

### Target Variable

* **SalePrice**

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Joblib
* Jupyter Notebook

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/ragul-1021/House-Price-Prediction.git
```

Navigate to the project directory:

```bash
cd House-Price-Prediction
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Train the model:

```bash
python src/train.py
```

Predict house prices:

```bash
python src/predict.py
```

---

## 📈 Evaluation Metrics

The regression model is evaluated using:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

These metrics help assess the model's prediction accuracy and overall performance.

---

## 🎯 Learning Outcomes

This project helped me gain practical experience in:

* Data preprocessing
* Feature engineering
* Categorical variable encoding
* Regression modeling
* Model evaluation
* Building an end-to-end machine learning project
* Version control using Git and GitHub

---

## 🔮 Future Improvements

* Compare multiple regression algorithms
* Perform hyperparameter tuning
* Apply feature selection techniques
* Deploy the model using Streamlit or FastAPI

---

## 👨‍💻 Author

**Ragul AR**

GitHub: https://github.com/ragul-1021

If you found this project useful, consider giving it a ⭐ on GitHub.
