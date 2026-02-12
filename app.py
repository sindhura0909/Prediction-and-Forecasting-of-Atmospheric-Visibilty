"""
Flask API Server for Air Traffic Control & Flight Maintenance
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from services.flight_prediction_service import FlightPredictionService
from services.air_traffic_analysis import AirTrafficAnalysisService
from services.maintenance_service import MaintenanceService
import logging
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Initialize services
flight_service = FlightPredictionService()
traffic_service = AirTrafficAnalysisService()
maintenance_service = MaintenanceService()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'models_loaded': flight_service.models_loaded
    })


@app.route('/api/predict/delay', methods=['POST'])
def predict_flight_delay():
    """
    Predict flight delay probability
    Expected input: {
        "flight_number": string,
        "departure_time": string,
        "arrival_time": string,
        "weather_conditions": string,
        "aircraft_type": string,
        "origin": string,
        "destination": string
    }
    """
    try:
        data = request.json
        prediction = flight_service.predict_delay(data)
        return jsonify({
            'success': True,
            'prediction': prediction,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Flight delay prediction error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/clearance/request', methods=['POST'])
def request_clearance():
    """
    Request flight clearance for takeoff/landing
    Expected input: {
        "flight_number": string,
        "aircraft_type": string,
        "departure_airport": string,
        "destination_airport": string,
        "altitude": float,
        "speed": float,
        "fuel_level": float
    }
    """
    try:
        data = request.json
        clearance = traffic_service.request_clearance(data)
        return jsonify({
            'success': True,
            'clearance': clearance,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Clearance request error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/traffic/analyze', methods=['POST'])
def analyze_air_traffic():
    """
    Analyze air traffic patterns and congestion
    Expected input: {
        "airport_code": string,
        "time_window": string,
        "active_flights": list,
        "runway_status": dict
    }
    """
    try:
        data = request.json
        analysis = traffic_service.analyze_traffic(data)
        return jsonify({
            'success': True,
            'analysis': analysis,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Traffic analysis error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/maintenance/predict', methods=['POST'])
def predict_maintenance():
    """
    Predict aircraft maintenance requirements
    Expected input: {
        "aircraft_id": string,
        "aircraft_type": string,
        "flight_hours": float,
        "cycles": int,
        "last_maintenance": string,
        "component": string
    }
    """
    try:
        data = request.json
        maintenance = maintenance_service.predict_maintenance(data)
        return jsonify({
            'success': True,
            'maintenance_prediction': maintenance,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Maintenance prediction error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/route/optimize', methods=['POST'])
def optimize_route():
    """
    Optimize flight route based on weather and traffic
    Expected input: {
        "origin": string,
        "destination": string,
        "aircraft_type": string,
        "weather_data": dict,
        "fuel_capacity": float,
        "departure_time": string
    }
    """
    try:
        data = request.json
        route = flight_service.optimize_route(data)
        return jsonify({
            'success': True,
            'optimized_route': route,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Route optimization error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/models/info', methods=['GET'])
def get_models_info():
    """Get information about loaded ML models"""
    try:
        models_info = flight_service.get_models_info()
        return jsonify({
            'success': True,
            'models': models_info
        })
    except Exception as e:
        logger.error(f"Models info error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    logger.info("Starting Flask API server...")
    app.run(host='0.0.0.0', port=5000, debug=True)
