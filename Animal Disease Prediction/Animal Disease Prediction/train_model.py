import os
import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
from sklearn.metrics import accuracy_score
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

def generate_synthetic_data():
    """
    Generate synthetic animal health dataset.
    This is only used if no dataset is provided.
    """
    logger.info("Generating synthetic animal health dataset")
    
    np.random.seed(42)
    n_samples = 1000
    animal_types = ['Dog', 'Cat', 'Cow', 'Horse', 'Sheep', 'Goat', 'Pig', 'Chicken']
    breeds = {
        'Dog': ['Labrador', 'German Shepherd', 'Bulldog', 'Golden Retriever', 'Beagle'],
        'Cat': ['Persian', 'Siamese', 'Maine Coon', 'Ragdoll', 'Bengal'],
        'Cow': ['Holstein', 'Angus', 'Jersey', 'Hereford', 'Brahman'],
        'Horse': ['Arabian', 'Thoroughbred', 'Quarter Horse', 'Appaloosa', 'Morgan'],
        'Sheep': ['Merino', 'Suffolk', 'Dorset', 'Hampshire', 'Cheviot'],
        'Goat': ['Nubian', 'Alpine', 'Saanen', 'Boer', 'Angora'],
        'Pig': ['Duroc', 'Yorkshire', 'Hampshire', 'Berkshire', 'Landrace'],
        'Chicken': ['Leghorn', 'Rhode Island Red', 'Plymouth Rock', 'Orpington', 'Sussex']
    }
    genders = ['Male', 'Female']
    diseases = {
        'Dog': ['Canine Parvovirus', 'Kennel Cough', 'Canine Distemper', 'Heartworm Disease', 'Leptospirosis'],
        'Cat': ['Feline Leukemia', 'Feline Infectious Peritonitis', 'Feline Immunodeficiency Virus', 'Feline Calicivirus', 'Rabies'],
        'Cow': ['Bovine Respiratory Disease', 'Foot and Mouth Disease', 'Mastitis', 'Bovine Viral Diarrhea', 'Anthrax'],
        'Horse': ['Equine Influenza', 'Strangles', 'Equine Herpesvirus', 'Equine Encephalomyelitis', 'Tetanus'],
        'Sheep': ['Foot Rot', 'Sheep Pox', 'Blue Tongue', 'Pulpy Kidney', 'Scrapie'],
        'Goat': ['Caprine Arthritis Encephalitis', 'Contagious Caprine Pleuropneumonia', 'Caseous Lymphadenitis', 'Johne\'s Disease', 'Mastitis'],
        'Pig': ['Swine Fever', 'Porcine Reproductive and Respiratory Syndrome', 'Swine Influenza', 'Erysipelas', 'Atrophic Rhinitis'],
        'Chicken': ['Avian Influenza', 'Newcastle Disease', 'Infectious Bronchitis', 'Fowl Cholera', 'Marek\'s Disease']
    }
    
    symptoms = [
        'Appetite Loss', 'Vomiting', 'Diarrhea', 'Nasal Discharge', 'Coughing',
        'Sneezing', 'Lethargy', 'Fever', 'Lameness', 'Weight Loss', 'Hair Loss',
        'Itching', 'Redness', 'Swelling', 'Bleeding', 'Difficulty Breathing',
        'Difficulty Urinating', 'Increased Urination', 'Increased Thirst'
    ]
    data_list = []
    for _ in range(n_samples):
        animal_type = np.random.choice(animal_types)
        breed = np.random.choice(breeds[animal_type])
        age = round(np.random.uniform(0.1, 15.0), 1) 
        gender = np.random.choice(genders)
        temperature = round(np.random.normal(38.5, 1.5), 1)
        num_symptoms = np.random.randint(1, 6)
        selected_symptoms = np.random.choice(symptoms, size=num_symptoms, replace=False)
        symptom_dict = {f"symptom_{s.lower().replace(' ', '_')}": 1 if s in selected_symptoms else 0 for s in symptoms}
        disease = np.random.choice(diseases[animal_type])
        sample = {
            'animal_type': animal_type,
            'breed': breed,
            'age': age,
            'gender': gender,
            'temperature': temperature,
            'disease': disease
        }
        sample.update(symptom_dict)
        
        data_list.append(sample)
    df = pd.DataFrame(data_list)
    os.makedirs('models', exist_ok=True)
    df.to_csv('models/animal_data.csv', index=False)
    logger.info(f"Generated dataset with {len(df)} samples and saved to models/animal_data.csv")
    
    return df

def train_and_save_model():
    """Train Random Forest model and save it to disk"""
    try:
        data_path = 'models/animal_data.csv'
        if not os.path.exists(data_path):
            df = generate_synthetic_data()
        else:
            df = pd.read_csv(data_path)
            logger.info(f"Loaded dataset with {len(df)} samples from {data_path}")
        y = df['disease']
        X = df.drop('disease', axis=1)
        categorical_cols = ['animal_type', 'breed', 'gender']
        encoders = {}
        
        for col in categorical_cols:
            if col in X.columns:
                encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
                encoded = encoder.fit_transform(X[[col]])
                encoded_df = pd.DataFrame(encoded, columns=[f"{col}_{cat}" for cat in encoder.categories_[0]])
                X = pd.concat([X.drop(col, axis=1), encoded_df], axis=1)
                encoders[col] = encoder
        label_encoder = LabelEncoder()
        y_encoded = label_encoder.fit_transform(y)
        X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
        rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
        rf_model.fit(X_train, y_train)
        y_pred = rf_model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        logger.info(f"Model accuracy: {accuracy:.4f}")
        feature_names = X.columns.tolist()
        model_data = {
            'model': rf_model,
            'feature_names': feature_names,
            'label_encoder': label_encoder,
            'encoders': encoders
        }
        
        os.makedirs('models', exist_ok=True)
        with open('models/data_model.pkl', 'wb') as f:
            pickle.dump(model_data, f)
        
        logger.info("Model trained and saved successfully")
        return accuracy
        
    except Exception as e:
        logger.error(f"Error training model: {e}")
        raise

if __name__ == "__main__":
    train_and_save_model()
