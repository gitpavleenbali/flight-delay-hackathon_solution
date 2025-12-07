"""
Flask API Server for Flight Delay Prediction

This server provides endpoints for:
1. /predict - Predicts the probability of flight delay based on day of week and airport
2. /airports - Returns a list of all airports with their IDs
3. /health - Health check endpoint

Run with: python app.py
"""

import pickle
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend access

# Load the trained model from pickle file
try:
    model = pickle.load(open('model.pkl', 'rb'))
    print("✅ Model loaded successfully")
except FileNotFoundError:
    print("❌ Error: model.pkl not found. Please run the notebook first to generate the model.")
    model = None


@app.route('/')
def home():
    """Home endpoint with API documentation"""
    return jsonify({
        'message': 'Flight Delay Prediction API',
        'version': '1.0',
        'endpoints': {
            '/predict': 'GET - Predict delay probability (params: day_of_week, airport_id)',
            '/airports': 'GET - Get list of all airports',
            '/health': 'GET - Health check'
        }
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None
    })


@app.route('/predict', methods=['GET'])
def predict():
    """
    Predict the probability of a flight being delayed by more than 15 minutes.
    
    Query Parameters:
        day_of_week (int): Day of week (1=Monday, 7=Sunday)
        airport_id (int): Destination airport ID
    
    Returns:
        JSON with certainty (probability not delayed) and delay (probability delayed)
    """
    if model is None:
        return jsonify({'error': 'Model not loaded. Please run the notebook first.'}), 500
    
    try:
        # Get parameters
        day_of_week = request.args.get('day_of_week')
        airport_id = request.args.get('airport_id')
        
        # Validate parameters exist
        if day_of_week is None or airport_id is None:
            return jsonify({
                'error': 'Missing required parameters',
                'required': ['day_of_week (1-7)', 'airport_id (int)']
            }), 400
        
        day_of_week = int(day_of_week)
        airport_id = int(airport_id)
        
        # Validate day_of_week range
        if day_of_week < 1 or day_of_week > 7:
            return jsonify({'error': 'day_of_week must be between 1 (Monday) and 7 (Sunday)'}), 400
        
        # Get prediction probabilities [not_delayed, delayed]
        prediction = model.predict_proba([[day_of_week, airport_id]])[0]
        
        certainty = float(prediction[0])  # Probability of NOT being delayed
        delay = float(prediction[1])      # Probability of being delayed
        
        return jsonify({
            'day_of_week': day_of_week,
            'airport_id': airport_id,
            'certainty': certainty,
            'delay': delay,
            'delay_percent': f"{delay:.1%}"
        })
        
    except ValueError as e:
        return jsonify({'error': 'Invalid parameters. day_of_week and airport_id must be integers.'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/airports', methods=['GET'])
def airports():
    """
    Get a list of all airports sorted alphabetically.
    
    Returns:
        JSON array of airports with id and name
    """
    try:
        with open('airports.csv', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Skip header line
        lines = lines[1:]
        
        # Parse CSV into list of dictionaries
        airport_list = []
        for line in lines:
            parts = line.strip().split(',', 1)  # Split on first comma only
            if len(parts) == 2:
                airport_list.append({
                    'id': int(parts[0]),
                    'name': parts[1]
                })
        
        # Sort by name
        airport_list = sorted(airport_list, key=lambda x: x['name'])
        
        return jsonify(airport_list)
        
    except FileNotFoundError:
        return jsonify({'error': 'airports.csv not found. Please run the notebook first.'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("🛫 Flight Delay Prediction API")
    print("=" * 50)
    print("Endpoints:")
    print("  GET /          - API info")
    print("  GET /health    - Health check")
    print("  GET /predict   - Predict delay probability")
    print("  GET /airports  - List all airports")
    print("=" * 50)
    print("Starting server on http://localhost:5000")
    print("=" * 50 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
