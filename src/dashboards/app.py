"""
Main Streamlit Dashboard Application
"""

import streamlit as st
import pandas as pd
from utils.helpers import load_data

# Page config
st.set_page_config(
    page_title="Food Delivery Analytics",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .stMetric {
        background-color: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    h1 {
        color: #667eea;
        font-weight: 700;
    }
    h2, h3 {
        color: #764ba2;
    }
    .css-1d391kg {
        background-color: #667eea;
    }
    </style>
""", unsafe_allow_html=True)

# Main page
st.title("🍔 Food Delivery Analytics Platform")
st.markdown("### Comprehensive insights into restaurant performance and demand forecasting")

st.markdown("---")

# Introduction
st.markdown("""
## 👋 Welcome to the Food Delivery Analytics Dashboard

This platform provides **end-to-end analytics** for food delivery operations, covering:

- **📊 Executive Summary**: High-level KPIs and trends
- **🏪 Restaurant Performance**: Detailed restaurant analytics and comparisons
- **📈 Demand Forecasting**: Time series predictions using ARIMA, SARIMA, and Prophet
- **🗺️ Geographic Intelligence**: Location-based insights and heatmaps

### 🚀 Quick Start Guide:
1. **Navigate** using the sidebar to explore different sections
2. **Filter** data using interactive controls in each page
3. **Download** insights and reports for presentations

---

### 📌 Project Overview:

**Data Coverage:**
- 500+ Restaurants across Kanpur
- 180 days of historical order data
- 10+ cuisines analyzed
- Geographic coverage across 10 areas

**Analytics Techniques:**
- Exploratory Data Analysis (EDA)
- Regression Modeling (Rating & Delivery Time Prediction)
- Time Series Forecasting (ARIMA, SARIMA, Prophet)
- Geographic Clustering Analysis

**Tech Stack:**
- Python, Pandas, NumPy
- Scikit-learn, Statsmodels, Prophet
- Plotly, Streamlit
- Folium (Maps)

---

### 📊 Navigate to different sections from the sidebar ⬅️
""")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; padding: 2rem;">
    <p>Built with ❤️ using Streamlit | Data Analytics Portfolio Project</p>
    <p>© 2025 Anurag | <a href="https://github.com/123456789ANURAG" target="_blank">GitHub</a> | 
    <a href="https://linkedin.com/in/anurag-your-profile" target="_blank">LinkedIn</a></p>
</div>
""", unsafe_allow_html=True)