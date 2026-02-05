import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle
import os

def train_model():
    data_path = 'data/processed/combined_algae_data.csv'
    df = pd.read_csv(data_path)

    # Features: Attenuation, CO2, AND Current Intensity
    X = df[['Attenuation', 'CO2', 'Current_Intensity']]
    y = df['Target_Intensity']

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    os.makedirs('models', exist_ok=True)
    with open('models/algae_brain.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("AI Model trained with Intensity input and saved.")

if __name__ == "__main__":
    train_model()