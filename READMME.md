# Traffic Accident Prediction System

## Project Overview

The Traffic Accident Prediction System is a data science project that analyzes traffic accident data and predicts accident severity using machine learning techniques.

This project demonstrates how data analysis and predictive modeling can help understand accident patterns and support smarter transportation planning.

---

## Features

* Exploratory Data Analysis (EDA)
* Accident severity visualization
* Weather and traffic condition analysis
* Machine Learning model for accident severity prediction
* Interactive dashboard for predictions
* Accident location visualization

---

## Technologies Used

Python
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
Streamlit
Folium

---

## Project Structure

traffic_accident_prediction

data

* traffic_accidents_dataset.csv

models

* accident_model.pkl

src

* preprocessing.py
* train_model.py
* visualization.py

dashboard

* app.py

notebooks

* analysis.ipynb

requirements.txt
README.md

---

## Machine Learning Model

The project uses a Random Forest Classifier to predict accident severity based on several features such as:

* Latitude
* Longitude
* Temperature
* Humidity
* Visibility
* Wind Speed

---

## Exploratory Data Analysis

The analysis notebook includes multiple visualizations such as:

* Accident severity distribution
* Weather condition analysis
* Traffic density analysis
* Road type analysis
* Correlation heatmap
* Accident location scatter plot
* Pairplot for feature relationships

---

## How to Run the Project

### Install Dependencies

pip install -r requirements.txt

### Train the Model

python src/train_model.py

### Run the Dashboard

streamlit run dashboard/app.py

---

## Dashboard Features

The interactive dashboard allows users to:

* View accident data
* Predict accident severity
* Visualize accident locations on a map

---

## Author

Muhammad Saad
Aspiring Data Scientist
