"""
Restaurant Performance Dashboard
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.helpers import load_data, plot_scatter

st.set_page_config(page_title="Restaurant Performance", page_icon="🏪", layout="wide")

# Load data
data = load_data()
metrics = data['metrics']
restaurants = data['restaurants']

# Title
st.title("🏪 Restaurant Performance Analysis")
st.markdown("### Detailed insights into restaurant metrics and performance")
st.markdown("---")

# Filters in sidebar
st.sidebar.header("🔍 Filters")

# Cuisine filter
cuisines = ['All'] + sorted(restaurants['cuisine'].unique().tolist())
selected_cuisine = st.sidebar.selectbox("Select Cuisine", cuisines)

# Area filter
areas = ['All'] + sorted(restaurants['area'].unique().tolist())
selected_area = st.sidebar.selectbox("Select Area", areas)

# Price range filter
price_range = st.sidebar.slider(
    "Cost for Two (₹)",
    int(restaurants['cost_for_two'].min()),
    int(restaurants['cost_for_two'].max()),
    (int(restaurants['cost_for_two'].min()), int(restaurants['cost_for_two'].max()))
)

# Apply filters
filtered_data = metrics.copy()
if selected_cuisine != 'All':
    filtered_data = filtered_data[filtered_data['cuisine'] == selected_cuisine]
if selected_area != 'All':
    filtered_data = filtered_data[filtered_data['area'] == selected_area]
filtered_data = filtered_data[
    (filtered_data['cost_for_two'] >= price_range[0]) & 
    (filtered_data['cost_for_two'] <= price_range[1])
]

st.sidebar.markdown(f"**Showing {len(filtered_data)} restaurants**")

# Top metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_rating = filtered_data['rating'].mean()
    st.metric("Average Rating", f"{avg_rating:.2f} ⭐")

with col2:
    avg_delivery = filtered_data['avg_delivery_time'].mean()
    st.metric("Avg Delivery Time", f"{avg_delivery:.0f} min")

with col3:
    total_orders = filtered_data['total_orders'].sum()
    st.metric("Total Orders", f"{total_orders:,.0f}")

with col4:
    total_revenue = filtered_data['total_revenue'].sum()
    st.metric("Total Revenue", f"₹{total_revenue/1000:.0f}K")

st.markdown("---")

# Charts Row 1
col1, col2 = st.columns(2)

with col1:
    st.subheader("⭐ Rating vs Order Volume")
    fig = plot_scatter(filtered_data, 'rating', 'total_orders', 
                      'Restaurant Rating vs Total Orders',
                      color='total_revenue', size='total_orders')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("💰 Price vs Rating")
    fig = plot_scatter(filtered_data, 'cost_for_two', 'rating',
                      'Cost for Two vs Rating',
                      color='cuisine')
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Charts Row 2
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top 10 Restaurants by Orders")
    top_10 = filtered_data.nlargest(10, 'total_orders')[['name', 'total_orders', 'rating', 'cuisine']]
    fig = px.bar(top_10, x='total_orders', y='name', orientation='h',
                title='Top Performing Restaurants',
                color='rating', color_continuous_scale='Purples',
                hover_data=['cuisine'])
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        height=500,
        yaxis={'categoryorder':'total ascending'}
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📊 Delivery Time Distribution")
    fig = px.histogram(filtered_data, x='avg_delivery_time', nbins=30,
                      title='Distribution of Average Delivery Times',
                      color_discrete_sequence=['#667eea'])
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Detailed Table
st.subheader("📋 Restaurant Details")

# Prepare display data
display_data = filtered_data[[
    'name', 'cuisine', 'area', 'rating', 'cost_for_two', 
    'total_orders', 'avg_delivery_time', 'total_revenue'
]].copy()

display_data['total_revenue'] = display_data['total_revenue'].apply(lambda x: f"₹{x:,.0f}")
display_data['cost_for_two'] = display_data['cost_for_two'].apply(lambda x: f"₹{x}")
display_data['avg_delivery_time'] = display_data['avg_delivery_time'].apply(lambda x: f"{x:.0f} min")

display_data = display_data.sort_values('total_orders', ascending=False)

st.dataframe(display_data, use_container_width=True, height=400)

# Download button
csv = display_data.to_csv(index=False)
st.download_button(
    label="📥 Download Restaurant Performance Data",
    data=csv,
    file_name="restaurant_performance.csv",
    mime="text/csv"
)