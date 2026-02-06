"""
House Price Prediction - Flask Web Application
"""

from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Features for house price prediction
features = ['RM', 'LSTAT', 'PTRATIO', 'NOX', 'AGE', 'CHAS']

# Simple linear regression coefficients (demo model)
# These are example coefficients for the house price prediction model
model_coefficients = {
    'RM': 4200,        # Room count - increases price
    'LSTAT': -500,     # Lower status percentage - decreases price
    'PTRATIO': -1000,  # Pupil-teacher ratio - decreases price
    'NOX': -5000,      # Nitric oxide - decreases price
    'AGE': -50,        # Age - slightly decreases price
    'CHAS': 2000       # River proximity - increases price
}

model_loaded = True

@app.route('/')
def home():
    """Render the home page"""
    return render_template('index.html', model_loaded=model_loaded)

@app.route('/api/features', methods=['GET'])
def get_features():
    """Return the list of features for the form"""
    if model_loaded:
        return jsonify({
            'success': True,
            'features': features,
            'count': len(features)
        })
    else:
        return jsonify({
            'success': False,
            'error': 'Model not loaded'
        }), 500

@app.route('/api/predict', methods=['POST'])
def predict():
    """Predict house price based on input features"""
    if not model_loaded:
        return jsonify({
            'success': False,
            'error': 'Model not loaded. Please train the model first.'
        }), 500
    
    # Define reasonable ranges for each feature (based on Boston Housing dataset)
    feature_ranges = {
        'RM': (3.5, 9.0),           # Average rooms
        'LSTAT': (1.7, 38.0),       # Lower status %
        'PTRATIO': (12.6, 22.0),    # Pupil-teacher ratio
        'NOX': (0.4, 0.9),          # Nitric oxide level
        'AGE': (2, 100),            # Building age %
        'CHAS': (0, 1)              # River proximity (binary)
    }
    
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Create feature array
        feature_values = {}
        for feature in features:
            if feature in data:
                try:
                    value = float(data[feature])
                    
                    # Validate value is within reasonable range
                    if feature in feature_ranges:
                        min_val, max_val = feature_ranges[feature]
                        if value < min_val or value > max_val:
                            return jsonify({
                                'success': False,
                                'error': f'{feature} out of range. Expected {min_val}-{max_val}, got {value}'
                            }), 400
                    
                    feature_values[feature] = value
                except ValueError:
                    return jsonify({
                        'success': False,
                        'error': f'Invalid value for {feature}: must be a number'
                    }), 400
            else:
                return jsonify({
                    'success': False,
                    'error': f'Missing feature: {feature}'
                }), 400
        
        # Simple linear regression prediction
        # Base price
        prediction = 20  # Base price in thousands
        
        # Add contributions from each feature
        for feature, value in feature_values.items():
            coefficient = model_coefficients.get(feature, 0)
            prediction += (coefficient * value / 1000)  # Convert to thousands
        
        # Clamp prediction to reasonable range (5k to 50k based on dataset)
        prediction = max(5, min(50, prediction))
        
        # Convert to actual dollar amount
        price_in_dollars = prediction * 1000
        
        return jsonify({
            'success': True,
            'prediction': round(prediction, 2),
            'price_dollars': round(price_in_dollars, 2),
            'message': f'Predicted house price: ${price_in_dollars:,.0f} (${prediction:.2f}k)'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error during prediction: {str(e)}'
        }), 500

@app.route('/about')
def about():
    """Render the about page"""
    model_info = {
        'features': len(features),
        'model_type': 'Linear Regression',
        'status': 'Ready'
    }
    
    return render_template('about.html', model_info=model_info)

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Page not found'}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    if not model_loaded:
        print("\n⚠️  WARNING: Model not found!")
        print("Please run 'python train_model.py' first to train the model.")
        print("\nStarting web server anyway for testing...")
    
    print("\n" + "=" * 70)
    print("HOUSE PRICE PREDICTION - WEB APPLICATION")
    print("=" * 70)
    print("\n🚀 Starting Flask application...")
    print("📍 Open your browser and go to: http://localhost:5000")
    print("=" * 70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
