# 🔧 PREDICTIVE MAINTENANCE COCKPIT & CLOUD DEPLOYER 🚀

Welcome to the **Predictive Maintenance Cockpit**! 🖥️ This application is a comprehensive suite built to train, evaluate, and simulate the deployment of a Machine Learning model designed for predictive maintenance of industrial machines. 🏭⚡

It combines a **scikit-learn Random Forest Classifier** backend with a high-fidelity, dark-themed, glassmorphic **single-screen cockpit dashboard** frontend! 🎨🌌

---

## 🌟 Features Breakdown

* ⚙️ **Forest Hyperparameter Optimization**: Drag sliders to customize `n_estimators` (number of trees) and `max_depth` (tree depth) and trigger retraining cycles with a click! ⚡
* 📊 **Engine Performance Metrics**: Watch accuracy, precision, recall, and F1-score update dynamically, along with a visual chart showing **Sensor Influence Weights** (feature importances)! 📈
* 🕹️ **Real-Time Sensor Sandbox**: Test the model with continuous slider controls for temperature, vibration, humidity, pressure, and rotational speed. The engine outputs classification outcome labels (Normal Operations vs. Failure Detected) instantly with confidence gauges! 🌡️
* ⚠️ **Automatic Data Drift Detection**: If you slide sensor feeds out of standard training boundaries, warning indicators light up instantly! 🚨
* 🌐 **Cloud Deployment Hub**: Simulates deploying the active model to **AWS SageMaker** ☁️ or **Google Cloud Vertex AI** ⚡. Watch real-time terminal output logs stream during node initialization! 🖥️
* 💰 **Hosting Cost Calculator**: Choose different compute instance classes (e.g. standard vs compute optimized) and adjust the operating hours slider to calculate monthly hosting costs in real-time! 💵
* 📝 **Production performance logging**: Streams current backend server output logs directly into the cockpit dashboard to monitor API performance! 👁️

---

## 🛠️ Tech Stack

* **Backend**: FastAPI (Python 3) 🐍
* **Machine Learning**: Scikit-Learn, Pandas, NumPy, Joblib 🤖
* **Frontend**: Pure HTML5, embedded Vanilla CSS (Glassmorphism & Neon theme), and pure Vanilla JS 🌐
* **Server**: Uvicorn ⚡
* **Environment**: Custom Python Virtual Environment (`venv`) ⚙️

---

## 🚀 Setup & Execution Guide

Follow these steps to run the cockpit on your local machine:

### 1️⃣ Prepare Environment & Install Dependencies
First, make sure the dependencies from `requirements.txt` are installed in your virtual environment:
```bash
# Windows command prompt/powershell
.\venv\Scripts\pip.exe install -r requirements.txt
```

### 2️⃣ Start the FastAPI Web Server ⚡
Run the Uvicorn dev server pointing to our main FastAPI application:
```bash
.\venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

### 3️⃣ Access the Dashboard Cockpit 🖥️
Open your browser and navigate to:
👉 **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## 📡 REST API Endpoint Map

Here are the key REST API routes exposed by the FastAPI server:

* 📄 `GET /` — Serves the unified cockpit dashboard UI.
* 📊 `GET /api/metrics` — Loads the current Random Forest performance metrics.
* ⚙️ `POST /api/train` — Triggers training of a new model.
  * *Body structure*:
    ```json
    { "n_estimators": 100, "max_depth": 6 }
    ```
* 🧪 `POST /api/predict` — Performs failure prediction and data drift checks on continuous features.
  * *Body structure*:
    ```json
    {
      "temperature": 92.4,
      "vibration": 1.15,
      "humidity": 45.0,
      "pressure": 1012.0,
      "rotational_speed": 2200.0
    }
    ```
* ☁️ `GET /api/cloud-profiles` — Returns available instance types and pricing for AWS SageMaker & Google Vertex AI.
* 🌐 `POST /api/deploy` — Simulates deployment on a selected instance type.
* ⏳ `GET /api/deploy/{deployment_id}/status` — Polls the progress of the active simulated cloud deployment.
* 📝 `GET /api/logs` — Streams current system logs for server performance monitoring.

---

Enjoy controlling your predictive maintenance engine! 🔧🤖🚀
