"""
Regression models for prediction
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.preprocessing import LabelEncoder
import joblib

class RegressionModels:
    def __init__(self, data):
        self.data = data
        self.models = {}
        self.encoders = {}
        
    def prepare_rating_prediction_data(self):
        """Prepare data for restaurant rating prediction"""
        df = self.data[['cuisine', 'area', 'cost_for_two', 'total_reviews', 
                       'delivery_time_min', 'has_offer', 'discount_percent', 'rating']].copy()
        
        # Encode categorical variables
        for col in ['cuisine', 'area']:
            le = LabelEncoder()
            df[f'{col}_encoded'] = le.fit_transform(df[col])
            self.encoders[col] = le
        
        df['has_offer'] = df['has_offer'].astype(int)
        
        # Features and target
        feature_cols = ['cuisine_encoded', 'area_encoded', 'cost_for_two', 
                       'total_reviews', 'delivery_time_min', 'has_offer', 'discount_percent']
        X = df[feature_cols]
        y = df['rating']
        
        return train_test_split(X, y, test_size=0.2, random_state=42)
    
    def prepare_delivery_time_prediction_data(self):
        """Prepare data for delivery time prediction"""
        df = self.data[['cuisine', 'area', 'hour', 'is_weekend', 'is_rainy',
                       'cost_for_two', 'rating', 'delivery_time_actual']].copy()
        
        # Encode categorical variables (reuse encoders if available)
        for col in ['cuisine', 'area']:
            if col not in self.encoders:
                le = LabelEncoder()
                df[f'{col}_encoded'] = le.fit_transform(df[col])
                self.encoders[col] = le
            else:
                df[f'{col}_encoded'] = self.encoders[col].transform(df[col])
        
        df['is_weekend'] = df['is_weekend'].astype(int)
        df['is_rainy'] = df['is_rainy'].astype(int)
        
        feature_cols = ['cuisine_encoded', 'area_encoded', 'hour', 'is_weekend',
                       'is_rainy', 'cost_for_two', 'rating']
        X = df[feature_cols]
        y = df['delivery_time_actual']
        
        return train_test_split(X, y, test_size=0.2, random_state=42)
    
    def train_rating_models(self):
        """Train models for rating prediction"""
        print("\n📊 Training Rating Prediction Models...")
        X_train, X_test, y_train, y_test = self.prepare_rating_prediction_data()
        
        models = {
            'Linear Regression': LinearRegression(),
            'Ridge': Ridge(alpha=1.0),
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42)
        }
        
        results = []
        for name, model in models.items():
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            
            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            mae = mean_absolute_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            results.append({
                'Model': name,
                'RMSE': round(rmse, 4),
                'MAE': round(mae, 4),
                'R²': round(r2, 4)
            })
            
            self.models[f'rating_{name}'] = model
            
            print(f"   {name}: R² = {r2:.4f}, RMSE = {rmse:.4f}")
        
        return pd.DataFrame(results)
    
    def train_delivery_time_models(self):
        """Train models for delivery time prediction"""
        print("\n🚚 Training Delivery Time Prediction Models...")
        X_train, X_test, y_train, y_test = self.prepare_delivery_time_prediction_data()
        
        models = {
            'Linear Regression': LinearRegression(),
            'Ridge': Ridge(alpha=1.0),
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42)
        }
        
        results = []
        for name, model in models.items():
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            
            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            mae = mean_absolute_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            results.append({
                'Model': name,
                'RMSE': round(rmse, 4),
                'MAE': round(mae, 4),
                'R²': round(r2, 4)
            })
            
            self.models[f'delivery_{name}'] = model
            
            print(f"   {name}: R² = {r2:.4f}, RMSE = {rmse:.4f}")
        
        return pd.DataFrame(results)
    
    def save_models(self):
        """Save trained models"""
        joblib.dump(self.models, 'data/processed/regression_models.pkl')
        joblib.dump(self.encoders, 'data/processed/encoders.pkl')
        print("\n✅ Models saved successfully!")


if __name__ == "__main__":
    # Load featured data
    data = pd.read_csv('data/processed/featured_data.csv')
    
    # Train models
    rm = RegressionModels(data)
    rating_results = rm.train_rating_models()
    delivery_results = rm.train_delivery_time_models()
    
    # Save results
    rating_results.to_csv('data/processed/rating_model_results.csv', index=False)
    delivery_results.to_csv('data/processed/delivery_model_results.csv', index=False)
    
    # Save models
    rm.save_models()
    
    print("\n" + "="*50)
    print("RATING PREDICTION RESULTS:")
    print(rating_results.to_string(index=False))
    print("\nDELIVERY TIME PREDICTION RESULTS:")
    print(delivery_results.to_string(index=False))