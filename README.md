# 🍷 Wine Quality Prediction Using Machine Learning

## 📌 Project Overview

The **Wine Quality Prediction** project is a Machine Learning-based web application that predicts wine quality based on its physicochemical properties.

The project uses the **K-Nearest Neighbors (KNN) Classification Algorithm** to analyze different wine characteristics and predict the quality of wine.

A user-friendly frontend is connected to a Python backend, allowing users to enter wine parameters and receive predictions through a web interface.

## 🎯 Project Objective

The main objective of this project is to build a Machine Learning model that predicts wine quality using various chemical properties.

The application helps users understand how different physicochemical characteristics contribute to wine quality classification.

## 🧠 Machine Learning Algorithm

**K-Nearest Neighbors (KNN)**

- Algorithm: KNN Classification
- Number of Neighbors (K): 5
- Distance Metric: Euclidean Distance
- Task: Classification
- Prediction: Wine Quality

## 📊 Dataset Features

The model uses the following 11 input features:

1. Fixed Acidity
2. Volatile Acidity
3. Citric Acid
4. Residual Sugar
5. Chlorides
6. Free Sulfur Dioxide
7. Total Sulfur Dioxide
8. Density
9. Sulphates
10. Alcohol
11. Wine-related physicochemical measurements

## 🛠️ Technologies Used

**Programming Language**
- Python

**Machine Learning**
- Scikit-learn
- NumPy
- Pandas

**Frontend**
- HTML
- CSS

**Backend**
- Flask

**Model Storage**
- Pickle

**Development Tools**
- Jupyter Notebook / Google Colab
- PyCharm
- Git & GitHub

## ⚙️ Project Workflow

1. Dataset Collection
2. Data Preprocessing
3. Exploratory Data Analysis
4. Model Training using KNN
5. Model Evaluation
6. Model Serialization using Pickle
7. Frontend Development using HTML and CSS
8. Backend Integration using Flask
9. User Input Processing
10. Wine Quality Prediction

## 📂 Project Structure

```text
Wine-Quality-Prediction/
│
├── app.py
├── wine_quantity_prediction.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── requirements.txt
│
└── README.md
```

*Note: Update this structure if your actual GitHub folder names are different.*

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Wine-Quality-Prediction
```

### Step 3: Install Required Libraries

```bash
pip install flask numpy pandas scikit-learn
```

### Step 4: Run the Application

```bash
python app.py
```

### Step 5: Open in Browser

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

## 💻 Application Features

- User-friendly web interface.
- Input fields for wine physicochemical properties.
- Machine Learning-based prediction.
- Flask backend integration.
- Real-time prediction through the web application.
- Trained model loaded using Pickle.

## 🔮 Future Enhancements

- Improve prediction accuracy through hyperparameter tuning.
- Compare different classification algorithms.
- Deploy the application on a cloud platform.
- Improve the user interface and user experience.
- Add visualizations for better understanding of wine characteristics.

## 👨‍💻 Author

**Aniketh Amidwar**

Machine Learning | Python | Data Science

## ⭐ Acknowledgement

This project was developed as part of my Machine Learning practical learning journey to gain hands-on experience in model development, frontend design, backend integration, and real-world application development.

---

⭐ If you find this project useful, don't forget to give it a star!
