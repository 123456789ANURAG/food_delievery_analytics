"""
Helper functions for dashboard
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def load_data():
    """Load all processed data"""
    restaurants = pd.read_csv('data/processed/restaurants.csv')
    orders = pd.read_csv('data/processed/orders.csv')
    featured = pd.read_csv('data/processed/featured_data.csv')
    daily = pd.read_csv('data/processed/daily_aggregates.csv')
    metrics = pd.read_csv('data/processed/restaurant_metrics.csv')
    
    # Convert date columns
    orders['date'] = pd.to_datetime(orders['date'])
    featured['date'] = pd.to_datetime(featured['date'])
    daily['date'] = pd.to_datetime(daily['date'])
    
    return {
        'restaurants': restaurants,
        'orders': orders,
        'featured': featured,
        'daily': daily,
        'metrics': metrics
    }

def create_metric_card(title, value, delta=None, prefix="", suffix=""):
    """Create a metric display"""
    # Format the value - handle both numbers and strings
    if isinstance(value, (int, float)):
        formatted_value = f"{value:,.2f}" if isinstance(value, float) else f"{value:,}"
    else:
        formatted_value = str(value)
    
    if delta:
        return f"""
        <div style="padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <h4 style="color: white; margin: 0; font-size: 0.9rem;">{title}</h4>
            <h2 style="color: white; margin: 0.5rem 0; font-size: 2rem;">{prefix}{formatted_value}{suffix}</h2>
            <p style="color: #e0e0e0; margin: 0; font-size: 0.8rem;">↑ {delta} from last period</p>
        </div>
        """
    else:
        return f"""
        <div style="padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <h4 style="color: white; margin: 0; font-size: 0.9rem;">{title}</h4>
            <h2 style="color: white; margin: 0.5rem 0; font-size: 2rem;">{prefix}{formatted_value}{suffix}</h2>
        </div>
        """

def plot_time_series(data, x, y, title, color='#667eea'):
    """Create time series plot"""
    fig = px.line(data, x=x, y=y, title=title)
    fig.update_traces(line_color=color, line_width=2)
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#333'),
        hovermode='x unified',
        height=400
    )
    return fig

def plot_bar_chart(data, x, y, title, color='#667eea'):
    """Create bar chart"""
    fig = px.bar(data, x=x, y=y, title=title)
    fig.update_traces(marker_color=color)
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#333'),
        height=400
    )
    return fig

def plot_pie_chart(data, values, names, title):
    """Create pie chart"""
    fig = px.pie(data, values=values, names=names, title=title,
                 color_discrete_sequence=px.colors.sequential.Purples_r)
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#333'),
        height=400
    )
    return fig

def plot_scatter(data, x, y, title, color=None, size=None):
    """Create scatter plot"""
    fig = px.scatter(data, x=x, y=y, title=title, color=color, size=size,
                    color_continuous_scale='Purples')
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#333'),
        height=400
    )
    return fig

def plot_heatmap(data, title):
    """Create correlation heatmap"""
    fig = px.imshow(data, title=title, color_continuous_scale='Purples',
                   aspect='auto')
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#333'),
        height=500
    )
    return fig