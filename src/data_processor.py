"""
Data processing and feature engineering
"""

import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self, restaurants_df, orders_df):
        self.restaurants = restaurants_df
        self.orders = orders_df
        
    def create_features(self):
        """Create engineered features"""
        # Merge orders with restaurant info
        merged = self.orders.merge(self.restaurants, on='restaurant_id', how='left')
        
        # Time-based features
        merged['date'] = pd.to_datetime(merged['date'])
        merged['month'] = merged['date'].dt.month
        merged['week'] = merged['date'].dt.isocalendar().week
        merged['day'] = merged['date'].dt.day
        
        # Peak hour indicator
        merged['is_peak_hour'] = merged['hour'].isin([12, 13, 19, 20, 21])
        
        # Price category
        merged['price_category'] = pd.cut(merged['cost_for_two'], 
                                         bins=[0, 250, 400, 1000],
                                         labels=['Budget', 'Mid-Range', 'Premium'])
        
        # Rating category
        merged['rating_category'] = pd.cut(merged['rating'], 
                                          bins=[0, 3.5, 4.0, 5.0],
                                          labels=['Low', 'Medium', 'High'])
        
        return merged
    
    def get_daily_aggregates(self):
        """Get daily order aggregates for time series"""
        daily = self.orders.groupby('date').agg({
            'order_id': 'count',
            'order_value': ['sum', 'mean'],
            'delivery_time_actual': 'mean',
            'customer_rating': 'mean'
        }).reset_index()
        
        daily.columns = ['date', 'total_orders', 'total_revenue', 
                        'avg_order_value', 'avg_delivery_time', 'avg_rating']
        daily['date'] = pd.to_datetime(daily['date'])
        
        return daily
    
    def get_restaurant_metrics(self):
        """Calculate restaurant-level metrics"""
        restaurant_orders = self.orders.groupby('restaurant_id').agg({
            'order_id': 'count',
            'order_value': ['sum', 'mean'],
            'delivery_time_actual': 'mean',
            'customer_rating': 'mean'
        }).reset_index()
        
        restaurant_orders.columns = ['restaurant_id', 'total_orders', 
                                     'total_revenue', 'avg_order_value',
                                     'avg_delivery_time', 'avg_customer_rating']
        
        # Merge with restaurant info
        metrics = self.restaurants.merge(restaurant_orders, on='restaurant_id', how='left')
        metrics = metrics.fillna(0)
        
        return metrics


if __name__ == "__main__":
    restaurants = pd.read_csv('data/processed/restaurants.csv')
    orders = pd.read_csv('data/processed/orders.csv')
    
    processor = DataProcessor(restaurants, orders)
    
    print("Creating features...")
    featured = processor.create_features()
    featured.to_csv('data/processed/featured_data.csv', index=False)
    
    print("Creating daily aggregates...")
    daily = processor.get_daily_aggregates()
    daily.to_csv('data/processed/daily_aggregates.csv', index=False)
    
    print("Creating restaurant metrics...")
    metrics = processor.get_restaurant_metrics()
    metrics.to_csv('data/processed/restaurant_metrics.csv', index=False)
    
    print("✅ Data processing complete!")