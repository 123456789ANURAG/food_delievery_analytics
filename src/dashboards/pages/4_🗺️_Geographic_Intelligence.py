"""
Geographic Intelligence Dashboard
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
from utils.helpers import load_data

st.set_page_config(page_title="Geographic Intelligence", page_icon="🗺️", layout="wide")

# Load data
data = load_data()
restaurants = data['restaurants']
metrics = data['metrics']

# Title
st.title("🗺️ Geographic Intelligence Dashboard")
st.markdown("### Location-based insights and restaurant clustering")
st.markdown("---")

# Area-wise metrics
st.subheader("📍 Area-wise Performance")

area_stats = restaurants.groupby('area').agg({
    'restaurant_id': 'count',
    'rating': 'mean',
    'cost_for_two': 'mean',
    'delivery_time_min': 'mean'
}).reset_index()

area_stats.columns = ['Area', 'Restaurant Count', 'Avg Rating', 'Avg Cost for Two', 'Avg Delivery Time']

# Merge with order data
area_orders = metrics.groupby('area')['total_orders'].sum().reset_index()
area_stats = area_stats.merge(area_orders, left_on='Area', right_on='area', how='left')
area_stats = area_stats.drop('area', axis=1)
area_stats['total_orders'] = area_stats['total_orders'].fillna(0)

# Sort by restaurant count
area_stats = area_stats.sort_values('Restaurant Count', ascending=False)

# Display metrics
col1, col2, col3 = st.columns(3)

with col1:
    top_area = area_stats.iloc[0]
    st.metric("Most Restaurants", f"{top_area['Area']}", f"{int(top_area['Restaurant Count'])} restaurants")

with col2:
    best_rated_area = area_stats.loc[area_stats['Avg Rating'].idxmax()]
    st.metric("Highest Rated Area", f"{best_rated_area['Area']}", f"{best_rated_area['Avg Rating']:.2f} ⭐")

with col3:
    fastest_area = area_stats.loc[area_stats['Avg Delivery Time'].idxmin()]
    st.metric("Fastest Delivery Area", f"{fastest_area['Area']}", f"{int(fastest_area['Avg Delivery Time'])} min")

st.markdown("---")

# Area comparison charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏪 Restaurant Distribution by Area")
    fig = px.bar(area_stats, x='Area', y='Restaurant Count',
                title='Number of Restaurants per Area',
                color='Restaurant Count',
                color_continuous_scale='Purples')
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        height=400,
        xaxis_tickangle=-45
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("⭐ Average Rating by Area")
    fig = px.bar(area_stats, x='Area', y='Avg Rating',
                title='Average Restaurant Rating per Area',
                color='Avg Rating',
                color_continuous_scale='Purples')
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        height=400,
        xaxis_tickangle=-45
    )
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Interactive Map
st.subheader("🗺️ Restaurant Location Map")

# Create map centered on Kanpur
m = folium.Map(
    location=[26.4499, 80.3319],
    zoom_start=12,
    tiles='OpenStreetMap'
)

# Add markers for each restaurant
for idx, row in restaurants.iterrows():
    # Color based on rating
    if row['rating'] >= 4.0:
        color = 'green'
    elif row['rating'] >= 3.5:
        color = 'orange'
    else:
        color = 'red'
    
    popup_text = f"""
    <b>{row['name']}</b><br>
    Cuisine: {row['cuisine']}<br>
    Rating: {row['rating']} ⭐<br>
    Cost for Two: ₹{row['cost_for_two']}<br>
    Delivery: {row['delivery_time_min']} min
    """
    
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=5,
        popup=folium.Popup(popup_text, max_width=200),
        color=color,
        fill=True,
        fillColor=color,
        fillOpacity=0.7
    ).add_to(m)

# Display map
st_folium(m, width=1200, height=500)

st.markdown("---")

# Cuisine distribution by area
st.subheader("🍽️ Cuisine Distribution Across Areas")

cuisine_area = restaurants.groupby(['area', 'cuisine']).size().reset_index(name='count')
top_cuisines_per_area = cuisine_area.sort_values('count', ascending=False).groupby('area').head(3)

fig = px.bar(top_cuisines_per_area, x='area', y='count', color='cuisine',
            title='Top 3 Cuisines per Area',
            barmode='group')
fig.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    height=500,
    xaxis_tickangle=-45
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Detailed area table
st.subheader("📊 Detailed Area Statistics")

display_stats = area_stats.copy()
display_stats['Avg Rating'] = display_stats['Avg Rating'].round(2)
display_stats['Avg Cost for Two'] = display_stats['Avg Cost for Two'].apply(lambda x: f"₹{x:.0f}")
display_stats['Avg Delivery Time'] = display_stats['Avg Delivery Time'].apply(lambda x: f"{x:.0f} min")
display_stats['total_orders'] = display_stats['total_orders'].apply(lambda x: f"{x:,.0f}")

st.dataframe(display_stats, use_container_width=True, height=400)

# Download button
csv = area_stats.to_csv(index=False)
st.download_button(
    label="📥 Download Area Statistics",
    data=csv,
    file_name="area_statistics.csv",
    mime="text/csv"
)

st.markdown("---")

# Geographic insights
st.subheader("💡 Geographic Insights")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    #### 🎯 High Density Areas
    - **Civil Lines**: Premium restaurants, higher prices
    - **Swaroop Nagar**: High volume, diverse cuisines
    - **Kakadeo**: Competitive market, lower prices
    """)

with col2:
    st.markdown("""
    #### 📈 Expansion Opportunities
    - **Arya Nagar**: Low restaurant density, high demand potential
    - **Shastri Nagar**: Underserved, fast delivery possible
    - **Tilak Nagar**: Growing area, moderate competition
    """)