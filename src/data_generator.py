"""
Generate synthetic but realistic food delivery data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

class FoodDeliveryDataGenerator:
    def __init__(self, n_restaurants=500, days=180):
        self.n_restaurants = n_restaurants
        self.days = days
        self.cuisines = ['North Indian', 'Chinese', 'South Indian', 'Fast Food', 
                        'Continental', 'Italian', 'Biryani', 'Street Food', 
                        'Desserts', 'Beverages']
        self.areas = ['Civil Lines', 'Swaroop Nagar', 'Kakadeo', 'Kalyanpur',
                     'Barra', 'Govind Nagar', 'Kidwai Nagar', 'Arya Nagar',
                     'Tilak Nagar', 'Shastri Nagar']
        
    def generate_restaurants(self):
        """Generate restaurant master data"""
        np.random.seed(42)
        
        restaurants = []
        for i in range(self.n_restaurants):
            cuisine = random.choice(self.cuisines)
            area = random.choice(self.areas)
            
            # Base rating influenced by cuisine and area
            base_rating = np.random.normal(3.8, 0.6)
            base_rating = max(2.5, min(5.0, base_rating))
            
            # Price range correlated with rating
            if base_rating > 4.2:
                cost_for_two = np.random.randint(400, 800)
            elif base_rating > 3.5:
                cost_for_two = np.random.randint(250, 450)
            else:
                cost_for_two = np.random.randint(150, 300)
            
            # Delivery time based on area and restaurant type
            base_delivery = np.random.randint(25, 50)
            
            restaurant = {
                'restaurant_id': f'REST_{i+1:04d}',
                'name': f'{cuisine} Restaurant {i+1}',
                'cuisine': cuisine,
                'area': area,
                'rating': round(base_rating, 1),
                'total_reviews': np.random.randint(50, 5000),
                'cost_for_two': cost_for_two,
                'delivery_time_min': base_delivery,
                'latitude': 26.4499 + np.random.uniform(-0.05, 0.05),
                'longitude': 80.3319 + np.random.uniform(-0.05, 0.05),
                'has_offer': np.random.choice([True, False], p=[0.3, 0.7]),
                'discount_percent': np.random.choice([0, 10, 20, 30, 40], p=[0.5, 0.2, 0.15, 0.1, 0.05])
            }
            restaurants.append(restaurant)
        
        return pd.DataFrame(restaurants)
    
    def generate_orders(self, restaurants_df):
        """Generate synthetic order data"""
        np.random.seed(42)
        
        orders = []
        start_date = datetime.now() - timedelta(days=self.days)
        
        for day in range(self.days):
            current_date = start_date + timedelta(days=day)
            day_of_week = current_date.weekday()
            is_weekend = day_of_week >= 5
            
            # Base orders per day
            if is_weekend:
                daily_orders = np.random.randint(800, 1200)
            else:
                daily_orders = np.random.randint(500, 800)
            
            # Festival boost (simulate some festivals)
            if day in [30, 60, 90, 120, 150]:  # Simulate festival days
                daily_orders = int(daily_orders * 1.5)
            
            # Weather impact (simulate rainy days)
            is_rainy = np.random.choice([True, False], p=[0.2, 0.8])
            if is_rainy:
                daily_orders = int(daily_orders * 1.3)
            
            for _ in range(daily_orders):
                # Peak hours: 12-2 PM (lunch) and 7-10 PM (dinner)
                hour_weights = [0.5]*6 + [1]*2 + [2]*4 + [3]*2 + [1]*4 + [2]*1 + [3]*3 + [1]*2
                hour = np.random.choice(range(24), p=np.array(hour_weights)/sum(hour_weights))
                
                # Select restaurant (higher rated restaurants get more orders)
                restaurant = restaurants_df.sample(1, weights=restaurants_df['rating']).iloc[0]
                
                # Order value influenced by cost_for_two
                order_value = np.random.normal(restaurant['cost_for_two']/2, 100)
                order_value = max(100, order_value)
                
                # Delivery time with variance
                delivery_time = restaurant['delivery_time_min'] + np.random.randint(-10, 15)
                if is_rainy:
                    delivery_time += np.random.randint(5, 15)
                delivery_time = max(15, delivery_time)
                
                order = {
                    'order_id': f'ORD_{len(orders)+1:06d}',
                    'restaurant_id': restaurant['restaurant_id'],
                    'date': current_date.date(),
                    'hour': hour,
                    'day_of_week': day_of_week,
                    'is_weekend': is_weekend,
                    'is_rainy': is_rainy,
                    'order_value': round(order_value, 2),
                    'delivery_time_actual': delivery_time,
                    'customer_rating': round(np.random.normal(restaurant['rating'], 0.5), 1)
                }
                order['customer_rating'] = max(1.0, min(5.0, order['customer_rating']))
                orders.append(order)
        
        return pd.DataFrame(orders)
    
    def generate_all_data(self):
        """Generate complete dataset"""
        print("Generating restaurant data...")
        restaurants_df = self.generate_restaurants()
        
        print("Generating order data...")
        orders_df = self.generate_orders(restaurants_df)
        
        # Save data
        restaurants_df.to_csv('data/processed/restaurants.csv', index=False)
        orders_df.to_csv('data/processed/orders.csv', index=False)
        
        print(f"\n✅ Data generation complete!")
        print(f"   - Restaurants: {len(restaurants_df)}")
        print(f"   - Orders: {len(orders_df)}")
        print(f"   - Date Range: {orders_df['date'].min()} to {orders_df['date'].max()}")
        
        return restaurants_df, orders_df


if __name__ == "__main__":
    import os
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    
    generator = FoodDeliveryDataGenerator(n_restaurants=500, days=180)
    restaurants_df, orders_df = generator.generate_all_data()