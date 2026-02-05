import pandas as pd
import numpy as np
import os

def process_data():
    raw_path = 'data/raw/algeas.csv'
    if not os.path.exists(raw_path):
        print(f"Error: {raw_path} not found.")
        return

    df = pd.read_csv(raw_path)

    # 1. Translate Population to Attenuation (Feedback signal)
    df['Attenuation'] = df['Population'] / 5000.0
    df['Attenuation'] = df['Attenuation'].clip(0.1, 0.95)

    # 2. Add 'Current_Intensity' (What the LED is currently at)
    # We simulate this as the base light level from your CSV
    df['Current_Intensity'] = (df['Light'] / df['Light'].max()) * 255
    
    # 3. Calculate 'Target_Intensity' (The AI's goal)
    # Logic: If Attenuation is high, Target should be higher than Current (Shadow boost)
    # If CO2 is high, we can push more light to increase scrubbing.
    # NEW BALANCED LOGIC:
    # 1. Start with a base intensity (130 PWM)
    # 2. Add light to penetrate density (Shadow Effect)
    # 3. Reduce light if CO2 is very high to save energy (Efficiency)
    df['Target_Intensity'] = 130 + (df['Attenuation'] * 110) - (df['CO2'] * 3)
    
    # 4. Final safety clip to keep it within 8-bit hardware limits (0-255)
    df['Target_Intensity'] = df['Target_Intensity'].clip(60, 250)

    os.makedirs('data/processed', exist_ok=True)
    df.to_csv('data/processed/combined_algae_data.csv', index=False)
    print("Data processing complete with Intensity parameters.")

if __name__ == "__main__":
    process_data()