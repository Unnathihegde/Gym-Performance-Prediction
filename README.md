# Gym Performance Prediction using Machine Learning

## Project Overview

Gym Performance Prediction using Machine Learning is an end-to-end Machine Learning project that predicts the number of calories burned during a workout session based on various fitness, health, and workout-related parameters.

The project covers the complete Machine Learning workflow, including data analysis, visualization, preprocessing, model training, evaluation, and deployment through a Streamlit web application.

---

## Problem Statement

Estimating calories burned during workouts is important for tracking fitness progress and maintaining a healthy lifestyle. This project uses Machine Learning techniques to predict calories burned based on workout characteristics and personal fitness metrics.

---

## Dataset

The project uses the **Gym Members Exercise Dataset**, which contains information about gym members and their workout sessions.

### Features

* Age
* Gender
* Weight (kg)
* Height (m)
* Max BPM
* Avg BPM
* Resting BPM
* Session Duration (hours)
* Workout Type
* Fat Percentage
* Water Intake (liters)
* Workout Frequency (days/week)
* Experience Level
* BMI

### Target Variable

* Calories Burned

---

## Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Streamlit
* Pickle

---

## Machine Learning Workflow

### 1. Data Understanding

* Loaded and explored the dataset
* Examined data types and feature information
* Identified numerical and categorical features

### 2. Exploratory Data Analysis (EDA)

Performed various visualizations to understand relationships between features and the target variable.

#### Visualizations

* Correlation Heatmap
* Scatter Plots
* Histograms
* Distribution Analysis
* Boxplots
* Countplots

#### Key Findings

* Session Duration showed a strong positive correlation with Calories Burned.
* Workout Frequency positively influenced calories burned.
* Water Intake showed positive correlation with workout performance.
* Experience Level had a positive relationship with calorie expenditure.
* Fat Percentage showed a negative correlation with Calories Burned.
* Workout categories were nearly balanced.
* Calories Burned and Session Duration showed a linear relationship.

### 3. Data Cleaning

* Checked for missing values
* Checked for duplicate records
* Analyzed outliers using boxplots

#### Observations

* No missing values found.
* No duplicate records found.
* Outliers were realistic and therefore retained.

### 4. Feature Engineering

#### Categorical Encoding

Applied One-Hot Encoding on:

* Gender
* Workout Type

#### Feature Scaling

Applied StandardScaler to normalize numerical features before training the model.

### 5. Train-Test Split

* Training Data: 80%
* Testing Data: 20%

### 6. Model Training

Used:

* Linear Regression

to predict Calories Burned based on workout and fitness metrics.

### 7. Model Evaluation

#### Performance Metrics

| Metric | Value |
|----------|----------|
| MAE | 30.27 |
| MSE | 1646.18 |
| RMSE | 40.57 |
| R² Score | 0.9803 |

#### Interpretation

The model achieved an R² Score of approximately **98%**, indicating excellent predictive performance and strong relationships between the selected features and calories burned.

---

## Model Insights

The most influential features identified by the model include:

* Session Duration
* BMI
* Gender

These features had a significant impact on predicting calories burned.

---

## Streamlit Web Application

A user-friendly Streamlit application was developed to allow users to input workout and fitness details and receive real-time calorie burn predictions.

### Features

* Interactive sliders and input fields
* Workout type selection
* Gender selection
* Real-time calorie prediction
* Clean and responsive interface

---

## Project Structure

```text
gym-performance-prediction-ml/
│
├── data/
│   └── gym_members_exercise_tracking.csv
│
├── notebooks/
│   └── EDA_and_Data_Preprocessing.ipynb
│
├── model.pkl
├── scaler.pkl
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/gym-performance-prediction-ml.git
cd gym-performance-prediction-ml
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit Application

```bash
streamlit run app.py
```

---

## Future Enhancements

* Random Forest Regressor
* XGBoost Regressor
* Fitness Recommendation System
* Workout Performance Dashboard
* Cloud Deployment
* User Authentication
* Progress Tracking System

---

## Learning Outcomes

Through this project, I gained practical experience in:

* Exploratory Data Analysis (EDA)
* Data Cleaning
* Data Visualization
* Feature Engineering
* One-Hot Encoding
* Feature Scaling
* Linear Regression
* Model Evaluation
* Streamlit Deployment
* End-to-End Machine Learning Workflow

---

## Results

* Successfully built a Machine Learning model to predict calories burned.
* Achieved an R² Score of 98%.
* Developed an interactive Streamlit web application for real-time predictions.
* Implemented a complete Machine Learning pipeline from data analysis to deployment.

---

## Author

### Unnathi U Hegde

Computer Science and Engineering  
BMS Institute of Technology and Management, Bengaluru
