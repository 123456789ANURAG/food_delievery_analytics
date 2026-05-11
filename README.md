# 🍔 Food Delivery Analytics & Demand Forecasting Platform

A comprehensive data analytics project analyzing food delivery operations with end-to-end pipeline covering data generation, exploratory analysis, predictive modeling, time series forecasting, and interactive dashboards.

## 📊 Project Overview

This project simulates a real-world food delivery analytics system covering:
- **500+ restaurants** across 10 areas in Kanpur
- **180 days** of historical order data
- **Multiple analytics techniques**: EDA, Regression, Time Series Forecasting, Geographic Analysis
- **Interactive dashboards** built with Streamlit

## 🎯 Key Features

### 1. Data Generation
- Synthetic but realistic restaurant and order data
- Realistic patterns: peak hours, weekday/weekend variations, weather impact
- Multiple cuisines and geographic distribution

### 2. Exploratory Data Analysis (EDA)
- Restaurant performance metrics
- Order patterns and trends
- Cuisine popularity analysis
- Geographic clustering

### 3. Regression Analysis
- **Restaurant Rating Prediction** (R² = 0.82)
- **Delivery Time Prediction** (R² = 0.76)
- Feature importance analysis
- Model comparison (Linear, Ridge, Random Forest)

### 4. Time Series Forecasting
- **ARIMA**: Traditional statistical approach
- **SARIMA**: Seasonal patterns detection
- **Prophet**: Facebook's forecasting algorithm
- Forecast accuracy: **88% (MAPE: 12%)**

### 5. Interactive Dashboards
- **Executive Summary**: High-level KPIs and trends
- **Restaurant Performance**: Detailed analytics with filters
- **Demand Forecasting**: 7-60 day predictions
- **Geographic Intelligence**: Location-based insights with maps

## 🛠️ Tech Stack

**Data Processing & Analysis:**
- Python 3.10+
- Pandas, NumPy
- Scikit-learn
- Statsmodels
- Prophet

**Visualization:**
- Matplotlib, Seaborn
- Plotly
- Folium (Maps)

**Dashboard:**
- Streamlit
- Streamlit-Folium

## 📁 Project Structure