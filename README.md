# SEM-AI-CROP-YIELD-PREDICTION-PROJECT
Digitaley Drive Hackathon 2025

# Crop Yield Prediction 🌾

This project utilizes machine learning to predict crop yield based on various environmental and agricultural factors. The model is built using Python, focusing on data preprocessing, model training, and evaluation to deliver an accurate predictive tool.

\<br\>

## 📊 Dataset

The dataset used in this project is sourced from Kaggle. It contains information on crop yield, along with a range of features such as region, soil type, weather conditions, and more.

**Dataset Link**: [Agriculture Crop Yield](https://www.kaggle.com/datasets/samuelotiattakorah/agriculture-crop-yield)

\<br\>

## ⚙️ How to Reproduce the Analysis

Follow these steps to set up your environment and run the analysis.

### 1\. Prerequisites

First, make sure you have Python installed. You'll need to install several libraries, including pandas, numpy, scikit-learn, matplotlib, and seaborn, using a package manager like `pip`.

### 2\. Project Structure

Ensure the `crop_yield.csv` file is in the same directory as your Python script or Jupyter Notebook. This allows the program to load the data correctly.

### 3\. Step-by-Step Code Walkthrough

#### **Step 1: Data Loading and Initial Exploration**

The process begins by importing all necessary libraries for data manipulation, visualization, and machine learning. The `crop_yield.csv` file is then loaded into a pandas DataFrame. The first five rows are displayed to confirm the data has been loaded correctly. An initial check is performed using `.info()` to understand the data types and identify any missing values. A further check with `.isnull().sum()` confirms there are no null values in the dataset.

#### **Step 2: Data Cleaning and Feature Analysis**

The code drops any rows with missing values, although the prior check showed the dataset is clean. A correlation matrix is generated for the numerical features and visualized with a heatmap to show the relationships between variables like `Rainfall_mm`, `Temperature_Celsius`, and `Yield_tons_per_hectare`. A statistical summary of the numerical data is also generated using the `.describe()` method. The distribution of categorical features, such as `Crop` and `Soil_Type`, is then visualized using bar plots to understand the frequency of each category. A specific check is performed to see if the value 'Maiz' exists in the 'Crop' column, and if so, those rows are dropped.

#### **Step 3: Preparing Data for the Model**

The dataset is divided into features (`X`) and the target variable (`Y`), which is `Yield_tons_per_hectare`. The data is then split into training and testing sets to evaluate the model's performance on unseen data. A `ColumnTransformer` is set up to apply different preprocessing techniques to different types of features. Numerical columns are scaled using `StandardScaler` to normalize their values, and categorical columns are converted into a numerical format using `OneHotEncoder`. This preprocessing ensures the data is in the correct format for the machine learning models.

#### **Step 4: Model Training and Evaluation**

Several regression models—`LinearRegression`, `Lasso`, `Ridge`, and `DecisionTreeRegressor`—are trained on the preprocessed training data. Each model's performance is then evaluated on the test set using two key metrics: **Mean Absolute Error (MAE)** and the **R-squared ($R^2$) score**. The results are printed to compare which model performs best.

#### **Step 5: Finalizing the Prediction Model**

Based on the evaluation, `LinearRegression` is chosen as the final model due to its high performance. This model is then used to create a function that can take new, single-row data as input. This function preprocesses the new data using the same `ColumnTransformer` that was fitted on the training data and then uses the trained `LinearRegression` model to predict the crop yield. A sample test case is provided to demonstrate how to use this prediction function and view the final result.
