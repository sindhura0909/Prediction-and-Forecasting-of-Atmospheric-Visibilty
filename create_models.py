"""
Script to generate flight traffic and maintenance ML model .pkl files
This creates dummy models for aviation demonstration purposes
"""
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
import os

def create_models():
    """Create and save aviation ML models"""
    
    models_dir = 'models'
    os.makedirs(models_dir, exist_ok=True)
    
    # 1. Flight Delay Prediction Model (Random Forest Regressor)
    print("Creating Flight Delay Prediction Model...")
    delay_model = RandomForestRegressor(n_estimators=100, random_state=42)
    # weather, aircraft_type, origin, destination, hour, day_of_week
    X_delay = np.random.rand(1000, 6)
    y_delay = np.random.rand(1000) * 120  # delay in minutes (0-120)
    delay_model.fit(X_delay, y_delay)
    
    with open(os.path.join(models_dir, 'flight_delay_model.pkl'), 'wb') as f:
        pickle.dump(delay_model, f)
    print("✓ Flight Delay Prediction Model saved")
    
    # 2. Maintenance Prediction Model (Gradient Boosting Classifier)
    print("Creating Maintenance Prediction Model...")
    maintenance_model = GradientBoostingRegressor(n_estimators=150, random_state=42)
    # flight_hours, cycles, time_since_maintenance, aircraft_type, component
    X_maintenance = np.random.rand(1000, 5) * 100
    y_maintenance = np.random.rand(1000)  # maintenance score 0-1
    maintenance_model.fit(X_maintenance, y_maintenance)
    
    with open(os.path.join(models_dir, 'maintenance_prediction_model.pkl'), 'wb') as f:
        pickle.dump(maintenance_model, f)
    print("✓ Maintenance Prediction Model saved")
    
    # 3. Route Optimization Model (Random Forest Regressor)
    print("Creating Route Optimization Model...")
    route_model = RandomForestRegressor(n_estimators=100, random_state=42)
    # origin, destination, aircraft_type, fuel_capacity, weather
    X_route = np.random.rand(1000, 5) * 100
    y_route = np.random.rand(1000) * 45000 + 25000  # altitude 25000-70000 feet
    route_model.fit(X_route, y_route)
    
    with open(os.path.join(models_dir, 'route_optimization_model.pkl'), 'wb') as f:
        pickle.dump(route_model, f)
    print("✓ Route Optimization Model saved")
    
    # 4. Safety Analysis Model (Random Forest Classifier)
    print("Creating Safety Analysis Model...")
    safety_model = RandomForestClassifier(n_estimators=120, random_state=42)
    # aircraft_age, maintenance_history, flight_hours, incidents, weather
    X_safety = np.random.rand(1000, 5) * 10
    y_safety = np.random.randint(0, 4, 1000)  # 4 safety levels
    safety_model.fit(X_safety, y_safety)
    
    with open(os.path.join(models_dir, 'safety_analysis_model.pkl'), 'wb') as f:
        pickle.dump(safety_model, f)
    print("✓ Safety Analysis Model saved")
    
    # 5. Flight Data Scaler (StandardScaler)
    print("Creating Flight Data Scaler...")
    flight_scaler = StandardScaler()
    flight_scaler.fit(X_delay)
    
    with open(os.path.join(models_dir, 'flight_data_scaler.pkl'), 'wb') as f:
        pickle.dump(flight_scaler, f)
    print("✓ Flight Data Scaler saved")
    
    # 6. Maintenance Scaler (StandardScaler)
    print("Creating Maintenance Data Scaler...")
    maintenance_scaler = StandardScaler()
    maintenance_scaler.fit(X_maintenance)
    
    with open(os.path.join(models_dir, 'maintenance_scaler.pkl'), 'wb') as f:
        pickle.dump(maintenance_scaler, f)
    print("✓ Maintenance Scaler saved")
    
    print("\n✅ All models created successfully!")
    print(f"Models saved in: {os.path.abspath(models_dir)}")
    
    # List created files
    print("\nCreated files:")
    for filename in os.listdir(models_dir):
        if filename.endswith('.pkl'):
            filepath = os.path.join(models_dir, filename)
            size = os.path.getsize(filepath)
            print(f"  - {filename} ({size:,} bytes)")


if __name__ == '__main__':
    create_models()
