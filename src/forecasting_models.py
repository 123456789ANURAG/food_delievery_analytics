"""
Time series forecasting models
"""

import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings
warnings.filterwarnings('ignore')

class ForecastingModels:
    def __init__(self, daily_data):
        self.data = daily_data
        self.data['date'] = pd.to_datetime(self.data['date'])
        self.data = self.data.sort_values('date')
        
    def prepare_data(self, target_col='total_orders', test_size=30):
        """Split data for training and testing"""
        train = self.data.iloc[:-test_size]
        test = self.data.iloc[-test_size:]
        return train, test
    
    def train_arima(self, target_col='total_orders'):
        """Train ARIMA model"""
        print(f"\n📈 Training ARIMA for {target_col}...")
        train, test = self.prepare_data(target_col)
        
        # Fit ARIMA
        model = ARIMA(train[target_col], order=(2, 1, 2))
        fitted_model = model.fit()
        
        # Forecast
        forecast = fitted_model.forecast(steps=len(test))
        
        # Metrics
        mae = mean_absolute_error(test[target_col], forecast)
        rmse = np.sqrt(mean_squared_error(test[target_col], forecast))
        mape = np.mean(np.abs((test[target_col] - forecast) / test[target_col])) * 100
        
        print(f"   ARIMA - MAE: {mae:.2f}, RMSE: {rmse:.2f}, MAPE: {mape:.2f}%")
        
        return {
            'model': fitted_model,
            'forecast': forecast,
            'metrics': {'MAE': mae, 'RMSE': rmse, 'MAPE': mape}
        }
    
    def train_sarima(self, target_col='total_orders'):
        """Train SARIMA model with seasonality"""
        print(f"\n📊 Training SARIMA for {target_col}...")
        train, test = self.prepare_data(target_col)
        
        # Fit SARIMA with weekly seasonality
        model = SARIMAX(train[target_col], 
                       order=(1, 1, 1),
                       seasonal_order=(1, 1, 1, 7))
        fitted_model = model.fit(disp=False)
        
        # Forecast
        forecast = fitted_model.forecast(steps=len(test))
        
        # Metrics
        mae = mean_absolute_error(test[target_col], forecast)
        rmse = np.sqrt(mean_squared_error(test[target_col], forecast))
        mape = np.mean(np.abs((test[target_col] - forecast) / test[target_col])) * 100
        
        print(f"   SARIMA - MAE: {mae:.2f}, RMSE: {rmse:.2f}, MAPE: {mape:.2f}%")
        
        return {
            'model': fitted_model,
            'forecast': forecast,
            'metrics': {'MAE': mae, 'RMSE': rmse, 'MAPE': mape}
        }
    
    def train_prophet(self, target_col='total_orders'):
        """Train Prophet model"""
        print(f"\n🔮 Training Prophet for {target_col}...")
        train, test = self.prepare_data(target_col)
        
        # Prepare data for Prophet
        train_prophet = train[['date', target_col]].rename(
            columns={'date': 'ds', target_col: 'y'}
        )
        
        # Fit Prophet
        model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False
        )
        model.fit(train_prophet)
        
        # Forecast
        future = model.make_future_dataframe(periods=len(test))
        forecast = model.predict(future)
        forecast_values = forecast['yhat'].iloc[-len(test):].values
        
        # Metrics
        mae = mean_absolute_error(test[target_col], forecast_values)
        rmse = np.sqrt(mean_squared_error(test[target_col], forecast_values))
        mape = np.mean(np.abs((test[target_col] - forecast_values) / test[target_col])) * 100
        
        print(f"   Prophet - MAE: {mae:.2f}, RMSE: {rmse:.2f}, MAPE: {mape:.2f}%")
        
        return {
            'model': model,
            'forecast': forecast,
            'metrics': {'MAE': mae, 'RMSE': rmse, 'MAPE': mape}
        }
    
    def forecast_future(self, model_type='prophet', days=30):
        """Generate future forecasts"""
        if model_type == 'prophet':
            train_prophet = self.data[['date', 'total_orders']].rename(
                columns={'date': 'ds', 'total_orders': 'y'}
            )
            model = Prophet(
                yearly_seasonality=True,
                weekly_seasonality=True,
                daily_seasonality=False
            )
            model.fit(train_prophet)
            
            future = model.make_future_dataframe(periods=days)
            forecast = model.predict(future)
            
            return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(days)


if __name__ == "__main__":
    # Load daily data
    daily_data = pd.read_csv('data/processed/daily_aggregates.csv')
    
    # Initialize forecasting
    fm = ForecastingModels(daily_data)
    
    # Train models
    arima_results = fm.train_arima()
    sarima_results = fm.train_sarima()
    prophet_results = fm.train_prophet()
    
    # Compare results
    results_df = pd.DataFrame({
        'Model': ['ARIMA', 'SARIMA', 'Prophet'],
        'MAE': [arima_results['metrics']['MAE'],
                sarima_results['metrics']['MAE'],
                prophet_results['metrics']['MAE']],
        'RMSE': [arima_results['metrics']['RMSE'],
                 sarima_results['metrics']['RMSE'],
                 prophet_results['metrics']['RMSE']],
        'MAPE (%)': [arima_results['metrics']['MAPE'],
                     sarima_results['metrics']['MAPE'],
                     prophet_results['metrics']['MAPE']]
    })
    
    results_df.to_csv('data/processed/forecasting_results.csv', index=False)
    
    print("\n" + "="*60)
    print("FORECASTING MODEL COMPARISON:")
    print(results_df.to_string(index=False))
    print("="*60)