import streamlit as st
import pickle
import numpy as np
import os

st.set_page_config(page_title="Algae AI Filter", page_icon="🌿")

@st.cache_resource
def load_brain():
    if os.path.exists('models/algae_brain.pkl'):
        with open('models/algae_brain.pkl', 'rb') as f:
            return pickle.load(f)
    return None

model = load_brain()

st.title("🌿 Smart-Adaptive Algae Bio-Filter")

if model is None:
    st.error("Please run the processor and trainer scripts first!")
else:
    # --- INPUTS ---
    st.sidebar.header("System Parameters")
    curr_int = st.sidebar.slider("Current LED Intensity (PWM)", 0, 255, 120)
    attenuation = st.sidebar.slider("Optical Attenuation", 0.0, 1.0, 0.5)
    co2 = st.sidebar.slider("CO2 Level (%)", 0.0, 15.0, 8.0)

    # --- PREDICTION ---
    # Input order must match trainer: [Attenuation, CO2, Current_Intensity]
    features = np.array([[attenuation, co2, curr_int]])
    next_int = model.predict(features)[0]

    # --- RESULTS ---
    st.subheader("AI Control Decision")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Suggested Intensity", f"{next_int:.1f} PWM", delta=f"{next_int - curr_int:.1f}")
        st.progress(next_int / 255)

    with col2:
        diff = next_int - curr_int
        # If the AI wants to change the light by more than 1%
        if diff > 2: 
            st.warning("Action: Boosting Light (Overcoming Shadow Effect)")
        elif diff < -2:
            st.info("Action: Dimming Light (Preventing Photo-inhibition)")
        else:
            st.success("Action: System at Biological Equilibrium")

    st.divider()
    st.write("This closed-loop predicts the next optimal intensity state based on current feedback.")