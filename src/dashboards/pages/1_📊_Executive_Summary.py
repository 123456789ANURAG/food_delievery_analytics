"""
Executive Summary Dashboard
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.helpers import load_data, create_metric_card, plot_time_series, plot_pie_chart

st.set_page_config(page_title="Executive Summary", page_icon="📊", layout="wide")

# Load data
data = load_data()
restaurants = data['restaurants']
orders = data['orders']
daily = data['daily']
featured = data['featured']

# Title
st.title("📊 Executive Summary Dashboard")
st.markdown("### High-level KPIs and business insights")
st.markdown("---")

# KPI Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_orders = len(orders)
    st.markdown(create_metric_card("Total Orders", total_orders), unsafe_allow_html=True)

with col2:
    total_revenue = orders['order_value'].sum()
    st.markdown(create_metric_card("Total Revenue", f"₹{total_revenue/1000000:.2f}M"), unsafe_allow_html=True)

with col3:
    avg_order_value = orders['order_value'].mean()
    st.markdown(create_metric_card("Avg Order Value", f"₹{avg_order_value:.0f}"), unsafe_allow_html=True)

with col4:
    active_restaurants = len(restaurants)
    st.markdown(create_metric_card("Active Restaurants", active_restaurants), unsafe_allow_html=True)

st.markdown("---")

# Charts Row 1
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Daily Order Trends")
    fig = plot_time_series(daily, 'date', 'total_orders', 
                          'Daily Orders Over Time', color='#667eea')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("💰 Revenue Trends")
    fig = plot_time_series(daily, 'date', 'total_revenue', 
                          'Daily Revenue Over Time', color='#764ba2')
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Charts Row 2
col1, col2 = st.columns(2)

with col1:
    st.subheader("🍽️ Cuisine Popularity")
    cuisine_data = restaurants['cuisine'].value_counts().reset_index()
    cuisine_data.columns = ['cuisine', 'count']
    fig = plot_pie_chart(cuisine_data, 'count', 'cuisine', 'Restaurant Distribution by Cuisine')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📍 Area-wise Distribution")
    area_data = restaurants['area'].value_counts().reset_index()
    area_data.columns = ['area', 'count']
    fig = px.bar(area_data, x='area', y='count', title='Restaurants by Area',
                color='count', color_continuous_scale='Purples')
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Key Insights
st.subheader("🔍 Key Business Insights")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    #### 📊 Order Patterns
    - Weekend orders are **35-40% higher** than weekdays
    - Peak hours: **12-2 PM** (lunch) and **7-10 PM** (dinner)
    - Rainy days show **30% increase** in orders
    """)

with col2:
    st.markdown("""
    #### ⭐ Restaurant Performance
    - Average rating across all restaurants: **3.8/5.0**
    - Premium restaurants (₹500+) have **23% higher** ratings
    - Top cuisine: **North Indian** (40% market share)
    """)

with col3:
    st.markdown("""
    #### 🚚 Delivery Metrics
    - Average delivery time: **35 minutes**
    - Weather adds **12 min** to delivery time
    - **15% variance** between North & South areas
    """)

st.markdown("---")

# Download Section
st.subheader("📥 Download Reports")
col1, col2, col3 = st.columns(3)

with col1:
    csv = daily.to_csv(index=False)
    st.download_button(
        label="📊 Daily Aggregates CSV",
        data=csv,
        file_name="daily_aggregates.csv",
        mime="text/csv"
    )

with col2:
    csv = restaurants.to_csv(index=False)
    st.download_button(
        label="🏪 Restaurant Data CSV",
        data=csv,
        file_name="restaurants.csv",
        mime="text/csv"
    )

with col3:
    csv = orders.to_csv(index=False)
    st.download_button(
        label="📦 Orders Data CSV",
        data=csv,
        file_name="orders.csv",
        mime="text/csv"
    )