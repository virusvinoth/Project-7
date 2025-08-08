import tensorflow as tf
import numpy as np
import joblib

heart_model = tf.keras.models.load_model("heart_model.h5")
heart_scaler = joblib.load("heart_scaler.pkl")

def predict_heart_disease(features: list):
    data = np.array([features])
    data_scaled = heart_scaler.transform(data)
    pred = heart_model.predict(data_scaled)
    return float(pred[0][0])
