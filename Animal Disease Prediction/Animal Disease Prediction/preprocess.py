import numpy as np
import pandas as pd

def preprocess_input(input_data, feature_names, encoders):
    """
    Preprocess user input to match the format expected by the model
    
    Args:
        input_data (dict): User input data
        feature_names (list): Names of features expected by the model
        encoders (dict): Dictionary of encoders for categorical features
    
    Returns:
        numpy array: Processed input ready for model prediction
    """
    input_df = pd.DataFrame([input_data])
    categorical_cols = ['animal_type', 'breed', 'gender']
    
    for col in categorical_cols:
        if col in input_df.columns and col in encoders:
            encoder = encoders[col]
            encoded = encoder.transform(input_df[[col]])
            encoded_df = pd.DataFrame(encoded, columns=[f"{col}_{cat}" for cat in encoder.categories_[0]])
            input_df = pd.concat([input_df.drop(col, axis=1), encoded_df], axis=1)
    full_input = pd.DataFrame(0, index=range(1), columns=feature_names)
    for col in input_df.columns:
        if col in full_input.columns:
            full_input[col] = input_df[col].values
    for col in input_df.columns:
        matching_cols = [feat for feat in feature_names if feat.startswith(f"{col}_")]
        for match in matching_cols:
            if match in full_input.columns:
                value_to_match = match.split('_')[-1]
                if input_df[col].values[0] == value_to_match:
                    full_input[match] = 1
    
    return full_input.values
