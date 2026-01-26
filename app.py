"""
Heart Disease Prediction Web Application
Flask-based web app for predicting heart disease using trained ML model
"""

from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model and feature names
model = joblib.load('heart_disease_model.pkl')
feature_names = joblib.load('feature_names.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        features = [
            float(request.form['age']),
            float(request.form['sex']),
            float(request.form['chest_pain_type']),
            float(request.form['bp']),
            float(request.form['cholesterol']),
            float(request.form['fbs_over_120']),
            float(request.form['ekg_results']),
            float(request.form['max_hr']),
            float(request.form['exercise_angina']),
            float(request.form['st_depression']),
            float(request.form['slope_of_st']),
            float(request.form['num_vessels_fluro']),
            float(request.form['thallium'])
        ]
        
        # Make prediction
        features_array = np.array(features).reshape(1, -1)
        prediction = model.predict(features_array)[0]
        probability = model.predict_proba(features_array)[0]
        
        result = {
            'prediction': 'Presence' if prediction == 1 else 'Absence',
            'probability_absence': round(probability[0] * 100, 2),
            'probability_presence': round(probability[1] * 100, 2),
            'risk_level': 'High Risk' if prediction == 1 else 'Low Risk'
        }
        
        return render_template('result.html', result=result)
    
    except Exception as e:
        return render_template('index.html', error=str(e))

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for predictions"""
    try:
        data = request.get_json()
        features = [
            data['age'],
            data['sex'],
            data['chest_pain_type'],
            data['bp'],
            data['cholesterol'],
            data['fbs_over_120'],
            data['ekg_results'],
            data['max_hr'],
            data['exercise_angina'],
            data['st_depression'],
            data['slope_of_st'],
            data['num_vessels_fluro'],
            data['thallium']
        ]
        
        features_array = np.array(features).reshape(1, -1)
        prediction = model.predict(features_array)[0]
        probability = model.predict_proba(features_array)[0]
        
        return jsonify({
            'success': True,
            'prediction': 'Presence' if prediction == 1 else 'Absence',
            'probability_absence': round(probability[0] * 100, 2),
            'probability_presence': round(probability[1] * 100, 2)
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    print("Starting Heart Disease Prediction Web App...")
    print(f"Open http://127.0.0.1:{port} in your browser")
    app.run(host='0.0.0.0', port=port, debug=False)
