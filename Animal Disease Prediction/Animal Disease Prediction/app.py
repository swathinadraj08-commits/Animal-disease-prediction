import os
import pickle
import logging
import numpy as np
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for, flash
from preprocess import preprocess_input
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "animal-disease-prediction-secret")
try:
    MODEL_PATH = 'models/data_model.pkl'
    if not os.path.exists(MODEL_PATH):
        from train_model import train_and_save_model
        train_and_save_model()
    
    with open(MODEL_PATH, 'rb') as f:
        model_data = pickle.load(f)
        model = model_data['model']
        feature_names = model_data['feature_names']
        label_encoder = model_data['label_encoder']
        encoders = model_data['encoders']
        logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Error loading model: {e}")
    model = None
    feature_names = []
    label_encoder = None
    encoders = {}
ANIMAL_TYPES = ['Dog', 'Cat', 'Cow', 'Horse', 'Sheep', 'Goat', 'Pig', 'Chicken']
SYMPTOMS = [
    'Appetite Loss', 'Vomiting', 'Diarrhea', 'Nasal Discharge', 'Coughing',
    'Sneezing', 'Lethargy', 'Fever', 'Lameness', 'Weight Loss', 'Hair Loss',
    'Itching', 'Redness', 'Swelling', 'Bleeding', 'Difficulty Breathing',
    'Difficulty Urinating', 'Increased Urination', 'Increased Thirst'
]

@app.route('/')
def index():
    """Render the main page with the input form"""
    return render_template('index.html', animal_types=ANIMAL_TYPES, symptoms=SYMPTOMS)

@app.route('/predict', methods=['POST'])
def predict():
    """Process form data and make a prediction"""
    try:
        data = {
            'animal_type': request.form.get('animal_type'),
            'breed': request.form.get('breed'),
            'age': request.form.get('age'),
            'gender': request.form.get('gender'),
            'temperature': request.form.get('temperature')
        }
        selected_symptoms = request.form.getlist('symptoms')
        if not data['animal_type'] or not data['age'] or not data['gender'] or not data['temperature']:
            flash('Please fill in all required fields', 'danger')
            return redirect(url_for('index'))
        
        try:
            data['age'] = float(data['age'])
            data['temperature'] = float(data['temperature'])
        except ValueError:
            flash('Age and temperature must be valid numbers', 'danger')
            return redirect(url_for('index'))
        for symptom in SYMPTOMS:
            data[f'symptom_{symptom.lower().replace(" ", "_")}'] = 1 if symptom in selected_symptoms else 0
        processed_input = preprocess_input(data, feature_names, encoders)
        if model is not None:
            prediction_proba = model.predict_proba(processed_input)[0]
            predicted_class_idx = np.argmax(prediction_proba)
            confidence = round(prediction_proba[predicted_class_idx] * 100, 2)
            predicted_disease = label_encoder.inverse_transform([predicted_class_idx])[0]
            top_indices = np.argsort(prediction_proba)[::-1][:3]
            top_diseases = []
            for idx in top_indices:
                disease = label_encoder.inverse_transform([idx])[0]
                prob = round(prediction_proba[idx] * 100, 2)
                top_diseases.append((disease, prob))
            
            return render_template('result.html', 
                                  disease=predicted_disease, 
                                  confidence=confidence,
                                  top_diseases=top_diseases,
                                  animal_data=data,
                                  selected_symptoms=selected_symptoms)
        else:
            flash('Model is not available. Please check logs.', 'danger')
            return redirect(url_for('index'))
            
    except Exception as e:
        logger.error(f"Error during prediction: {e}")
        flash(f'An error occurred during prediction: {str(e)}', 'danger')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
