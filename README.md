# Air Traffic Control & Flight Maintenance Backend

A Python-based backend system for managing air traffic control operations and aircraft maintenance predictions.

## Features

- **Flight Delay Prediction**: Predict flight delays based on weather, aircraft type, and route
- **Air Traffic Management**: Request flight clearances and analyze traffic patterns
- **Maintenance Prediction**: Predict aircraft maintenance requirements using ML models
- **Route Optimization**: Optimize flight routes for fuel efficiency and safety
- **Safety Analysis**: Analyze flight safety metrics

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate ML models:**
   ```bash
   python create_models.py
   ```

3. **Run the server:**
   ```bash
   python app.py
   ```

The API server will start on `http://localhost:5000`

## API Endpoints

### Health Check
- **GET** `/api/health` - Check API health status

### Flight Operations
- **POST** `/api/predict/delay` - Predict flight delay
- **POST** `/api/clearance/request` - Request flight clearance
- **POST** `/api/route/optimize` - Optimize flight route

### Traffic Management
- **POST** `/api/traffic/analyze` - Analyze air traffic patterns

### Maintenance
- **POST** `/api/maintenance/predict` - Predict aircraft maintenance needs

### Models
- **GET** `/api/models/info` - Get loaded models information

## Example Requests

### Predict Flight Delay
```json
POST /api/predict/delay
{
  "flight_number": "AA123",
  "departure_time": "14:30",
  "arrival_time": "18:45",
  "weather_conditions": "clear",
  "aircraft_type": "Boeing 737",
  "origin": "KJFK",
  "destination": "KLAX"
}
```

### Request Clearance
```json
POST /api/clearance/request
{
  "flight_number": "UA456",
  "aircraft_type": "Airbus A320",
  "departure_airport": "KJFK",
  "destination_airport": "KLAX",
  "altitude": 35000,
  "speed": 450,
  "fuel_level": 85
}
```

### Predict Maintenance
```json
POST /api/maintenance/predict
{
  "aircraft_id": "N12345",
  "aircraft_type": "Boeing 777",
  "flight_hours": 15000,
  "cycles": 5000,
  "last_maintenance": "2025-11-15T10:00:00",
  "component": "Engine"
}
```

## Project Structure

```
backend/
├── app.py                          # Main Flask application
├── config.py                       # Configuration settings
├── create_models.py                # Model generation script
├── requirements.txt                # Python dependencies
├── models/                         # ML model files (.pkl)
│   ├── flight_delay_model.pkl
│   ├── maintenance_prediction_model.pkl
│   ├── route_optimization_model.pkl
│   ├── safety_analysis_model.pkl
│   ├── flight_data_scaler.pkl
│   └── maintenance_scaler.pkl
├── services/                       # Business logic services
│   ├── flight_prediction_service.py
│   ├── air_traffic_analysis.py
│   └── maintenance_service.py
└── utils/                          # Utility functions
    ├── data_processing.py
    └── model_utils.py
```

## ML Models

The system uses the following machine learning models:

1. **Flight Delay Model**: Random Forest Regressor for delay prediction
2. **Maintenance Model**: Gradient Boosting Regressor for maintenance scoring
3. **Route Optimizer**: Random Forest Regressor for altitude optimization
4. **Safety Analyzer**: Random Forest Classifier for safety assessment

## Development

### Running in Development Mode
```bash
export FLASK_ENV=development  # Linux/Mac
set FLASK_ENV=development     # Windows
python app.py
```

### Running Tests
```bash
pytest
```

## Production Deployment

For production deployment, use a WSGI server like Gunicorn:

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Environment Variables

Create a `.env` file in the backend directory:

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
CORS_ORIGINS=https://yourdomain.com
WEATHER_API_KEY=your-weather-api-key
```

## License

This project is for demonstration purposes.

## Support

For issues or questions, please contact your development team.
