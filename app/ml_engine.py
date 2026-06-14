import os
import time
import json
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, "model.joblib")
METRICS_PATH = os.path.join(MODEL_DIR, "model_metrics.json")

# List of features in order
FEATURE_COLS = ["temperature", "vibration", "humidity", "pressure", "rotational_speed"]

def generate_synthetic_data(num_samples=1000, seed=42):
    """
    Generates synthetic predictive maintenance sensor data.
    Features:
      - temperature: 40.0 to 120.0 (°C)
      - vibration: 0.05 to 1.5 (mm/s)
      - humidity: 20.0 to 80.0 (%)
      - pressure: 950.0 to 1050.0 (hPa)
      - rotational_speed: 1000.0 to 3000.0 (rpm)
    Target:
      - failure: 0 (Normal), 1 (Failure)
    """
    np.random.seed(seed)
    
    # Generate continuous features using uniform/normal distributions
    temperature = np.random.uniform(40.0, 120.0, num_samples)
    vibration = np.random.uniform(0.05, 1.5, num_samples)
    humidity = np.random.uniform(20.0, 80.0, num_samples)
    pressure = np.random.uniform(950.0, 1050.0, num_samples)
    rotational_speed = np.random.uniform(1000.0, 3000.0, num_samples)
    
    # Base failure probabilities
    failure_prob = np.zeros(num_samples)
    
    for i in range(num_samples):
        prob = 0.01  # baseline failure chance
        
        # Rule 1: High temp & high vibration -> extreme wear
        if temperature[i] > 95.0 and vibration[i] > 1.0:
            prob += 0.80
        # Rule 2: Overpressure & high speed -> mechanical failure
        elif pressure[i] > 1030.0 and rotational_speed[i] > 2600.0:
            prob += 0.70
        # Rule 3: High humidity & high temperature -> insulation breakdown
        elif humidity[i] > 70.0 and temperature[i] > 90.0:
            prob += 0.45
            
        failure_prob[i] = min(prob, 0.99)
        
    # Assign binary labels based on probabilities
    failure = np.random.binomial(1, failure_prob)
    
    df = pd.DataFrame({
        "temperature": temperature,
        "vibration": vibration,
        "humidity": humidity,
        "pressure": pressure,
        "rotational_speed": rotational_speed,
        "failure": failure
    })
    
    return df

def train_model(n_estimators=100, max_depth=6, random_state=42):
    """
    Trains a Random Forest Classifier on the synthetic data,
    evaluates it, and saves the model and metrics files.
    """
    df = generate_synthetic_data(num_samples=1200, seed=random_state)
    
    X = df[FEATURE_COLS]
    y = df["failure"]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, 
        random_state=random_state, stratify=y
    )
    
    # Initialize and train
    model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state
    )
    
    start_time = time.time()
    model.fit(X_train, y_train)
    training_duration = time.time() - start_time
    
    # Evaluate
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]
    
    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred, zero_division=0)),
        "recall": float(recall_score(y_test, y_pred, zero_division=0)),
        "f1_score": float(f1_score(y_test, y_pred, zero_division=0)),
        "training_time_seconds": float(training_duration),
        "total_samples": len(df),
        "feature_importances": {
            feature: float(importance)
            for feature, importance in zip(FEATURE_COLS, model.feature_importances_)
        },
        "trained_at": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Save model and metrics
    joblib.dump(model, MODEL_PATH)
    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f, indent=4)
        
    return metrics

def load_deployed_model():
    """Loads the trained model model.joblib if it exists."""
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None

def load_metrics():
    """Loads model training metrics."""
    if os.path.exists(METRICS_PATH):
        with open(METRICS_PATH, "r") as f:
            return json.load(f)
    return None

def predict_single(model, features: dict):
    """
    Computes a prediction from a dictionary of features.
    Features: {temperature, vibration, humidity, pressure, rotational_speed}
    Also monitors for data drift (extreme out-of-bound inputs).
    """
    start_time = time.time()
    
    # Check for inputs matching features
    input_vector = []
    drift_warnings = []
    
    # Check drift criteria (ranges outside standard distribution)
    # temperature range [40, 120] -> >135 or <20 is drift
    if features.get("temperature", 70) > 135.0 or features.get("temperature", 70) < 20.0:
        drift_warnings.append("Temperature value outside nominal training bounds.")
    # vibration range [0.05, 1.5] -> >2.0 is drift
    if features.get("vibration", 0.5) > 2.0 or features.get("vibration", 0.5) < 0.0:
        drift_warnings.append("Vibration value outside nominal training bounds.")
    # rotational_speed range [1000, 3000] -> >3500 or <500 is drift
    if features.get("rotational_speed", 2000) > 3500.0 or features.get("rotational_speed", 2000) < 500.0:
        drift_warnings.append("Rotational speed value outside nominal training bounds.")
        
    for col in FEATURE_COLS:
        input_vector.append(features.get(col, 0.0))
        
    # Convert to DataFrame with feature names to prevent scikit-learn feature name mismatch warnings
    df_input = pd.DataFrame([input_vector], columns=FEATURE_COLS)
    
    prediction = int(model.predict(df_input)[0])
    probability = float(model.predict_proba(df_input)[0][1])
    
    latency_ms = (time.time() - start_time) * 1000
    
    return {
        "prediction": prediction,
        "probability": probability,
        "prediction_label": "Failure Detected" if prediction == 1 else "Normal Operations",
        "latency_ms": latency_ms,
        "drift_detected": len(drift_warnings) > 0,
        "drift_warnings": drift_warnings,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

# Mock Cloud Service Configs
CLOUD_PROFILES = {
    "sagemaker": {
        "platform_name": "AWS SageMaker",
        "description": "Deploying containerized container endpoints with autoscaling configurations.",
        "instances": [
            {"type": "ml.t2.medium", "cost": "$0.056/hour", "vcpu": 2, "memory": "4 GiB"},
            {"type": "ml.m5.large", "cost": "$0.115/hour", "vcpu": 2, "memory": "8 GiB"},
            {"type": "ml.c5.xlarge", "cost": "$0.204/hour", "vcpu": 4, "memory": "8 GiB"}
        ],
        "default_instance": "ml.t2.medium"
    },
    "vertex_ai": {
        "platform_name": "Google Vertex AI",
        "description": "Deploying models to Vertex AI Endpoints with direct logging pipelines.",
        "instances": [
            {"type": "n1-standard-2", "cost": "$0.095/hour", "vcpu": 2, "memory": "7.5 GiB"},
            {"type": "n1-standard-4", "cost": "$0.190/hour", "vcpu": 4, "memory": "15 GiB"},
            {"type": "n1-standard-8", "cost": "$0.380/hour", "vcpu": 8, "memory": "30 GiB"}
        ],
        "default_instance": "n1-standard-2"
    }
}
