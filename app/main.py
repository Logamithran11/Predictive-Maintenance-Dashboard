import os
import time
import json
import logging
from typing import Dict, Any, Optional
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel, Field

try:
    from . import ml_engine
except ImportError:
    import ml_engine

# Configure logging
LOG_FILE = os.path.join(os.path.dirname(__file__), "server.log")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(LOG_FILE, encoding="utf-8")
    ]
)
logger = logging.getLogger("PredictiveMaintenance")

app = FastAPI(
    title="Predictive Maintenance & Cloud Deployment Suite",
    description="REST API for predictive maintenance model training, predictions, metrics tracking, and mock cloud deployments.",
    version="1.0.0"
)

# In-memory deployment database to keep track of active deployments
active_deployments = {}

class TrainRequest(BaseModel):
    n_estimators: int = Field(default=100, ge=10, le=500, description="Number of trees in the forest")
    max_depth: int = Field(default=6, ge=2, le=20, description="Maximum depth of the tree")

class PredictRequest(BaseModel):
    temperature: float = Field(..., description="Temperature in °C (Nominal: 40-120)")
    vibration: float = Field(..., description="Vibration in mm/s (Nominal: 0.05-1.5)")
    humidity: float = Field(..., description="Humidity percentage (Nominal: 20-80)")
    pressure: float = Field(..., description="Pressure in hPa (Nominal: 950-1050)")
    rotational_speed: float = Field(..., description="Rotational speed in rpm (Nominal: 1000-3000)")

class DeployRequest(BaseModel):
    platform: str = Field(..., description="Cloud Platform: 'sagemaker' or 'vertex_ai'")
    instance_type: str = Field(..., description="Instance type for deployment")

# Ensure the model is preloaded on startup if it exists
model = None
try:
    model = ml_engine.load_deployed_model()
    if model:
        logger.info("Existing model loaded successfully on startup.")
    else:
        logger.warning("No existing model found on startup. Model needs training.")
except Exception as e:
    logger.error(f"Failed to load model on startup: {str(e)}")

@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    """Serves the dashboard user interface."""
    logger.info("Dashboard requested.")
    index_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Dashboard frontend file (index.html) not found."
        )

@app.get("/api/metrics")
async def get_metrics():
    """Fetches the training metrics of the deployed model."""
    logger.info("Fetching model metrics.")
    metrics = ml_engine.load_metrics()
    if not metrics:
        logger.warning("Metrics requested but no metrics found.")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Model has not been trained yet. No metrics available."
        )
    return metrics

@app.post("/api/train", status_code=status.HTTP_201_CREATED)
async def train(payload: TrainRequest):
    """Triggers retraining of the Random Forest model with specified parameters."""
    global model
    logger.info(f"Retraining model requested with n_estimators={payload.n_estimators}, max_depth={payload.max_depth}")
    try:
        metrics = ml_engine.train_model(
            n_estimators=payload.n_estimators,
            max_depth=payload.max_depth
        )
        # Reload the trained model
        model = ml_engine.load_deployed_model()
        logger.info(f"Model retrained successfully. Accuracy: {metrics.get('accuracy'):.4f}")
        return {
            "message": "Model trained and deployed successfully.",
            "metrics": metrics
        }
    except Exception as e:
        logger.error(f"Model training failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Model training failed: {str(e)}"
        )

@app.post("/api/predict")
async def predict(payload: PredictRequest):
    """Generates anomaly/failure prediction on real-time sensor features."""
    global model
    if model is None:
        # Try loading again just in case
        model = ml_engine.load_deployed_model()
        if model is None:
            logger.warning("Prediction requested but model is not trained/loaded.")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Model is not trained. Please train the model via /api/train first."
            )
            
    features = payload.model_dump()
    logger.info(f"Running prediction with features: {features}")
    
    try:
        result = ml_engine.predict_single(model, features)
        
        # Log prediction result & potential drift
        status_log = f"Prediction: {result['prediction_label']} (Probability: {result['probability']:.4f}, Latency: {result['latency_ms']:.2f}ms)"
        if result["drift_detected"]:
            status_log += f" | DRIFT DETECTED: {', '.join(result['drift_warnings'])}"
            logger.warning(status_log)
        else:
            logger.info(status_log)
            
        return result
    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Prediction engine error: {str(e)}"
        )

@app.get("/api/cloud-profiles")
async def get_cloud_profiles():
    """Returns the mock cloud provider specifications."""
    logger.info("Cloud profiles requested.")
    return ml_engine.CLOUD_PROFILES

@app.post("/api/deploy")
async def deploy_model(payload: DeployRequest):
    """Simulates deploying the model to Google Cloud Vertex AI or AWS SageMaker."""
    platform = payload.platform
    instance = payload.instance_type
    
    # Validation
    if platform not in ml_engine.CLOUD_PROFILES:
        logger.error(f"Deployment rejected: Invalid platform '{platform}'")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid platform. Supported: {list(ml_engine.CLOUD_PROFILES.keys())}"
        )
        
    profile = ml_engine.CLOUD_PROFILES[platform]
    instance_valid = any(inst["type"] == instance for inst in profile["instances"])
    if not instance_valid:
        logger.error(f"Deployment rejected: Invalid instance type '{instance}' for platform '{platform}'")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid instance type. Supported for {platform}: {[i['type'] for i in profile['instances']]}"
        )
        
    deployment_id = f"dep-{platform}-{int(time.time())}"
    logger.info(f"Simulating deployment: ID={deployment_id}, Platform={platform}, Instance={instance}")
    
    # Register deployment session details
    active_deployments[deployment_id] = {
        "deployment_id": deployment_id,
        "platform": platform,
        "platform_name": profile["platform_name"],
        "instance": instance,
        "status": "Initializing",
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "logs": [
            f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Launching environment setup for {profile['platform_name']} on {instance}...",
            f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Pulling standard inference docker image...",
            f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Authenticating service roles and container registry credentials..."
        ]
    }
    
    return active_deployments[deployment_id]

@app.get("/api/deploy/{deployment_id}/status")
async def get_deployment_status(deployment_id: str):
    """Polls/fetches the real-time simulation progress of a specific deployment."""
    if deployment_id not in active_deployments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Deployment simulation session not found."
        )
        
    dep = active_deployments[deployment_id]
    current_status = dep["status"]
    elapsed = time.time() - float(deployment_id.split("-")[-1])
    
    # Progress Simulation based on elapsed time
    if elapsed > 15 and current_status == "Deploying":
        dep["status"] = "Active"
        dep["endpoint_url"] = f"https://inference.{dep['platform']}.amazonaws.com/v1/models/maintenance:predict" if dep['platform'] == 'sagemaker' else f"https://us-central1-aiplatform.googleapis.com/v1/projects/predictive-maintenance/locations/us-central1/endpoints/{dep['deployment_id']}:predict"
        dep["logs"].append(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Load balancer configured. Routing requests to active pods.")
        dep["logs"].append(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Deployment completed successfully! REST API endpoint is active.")
        logger.info(f"Deployment {deployment_id} is now ACTIVE at endpoint: {dep['endpoint_url']}")
    elif elapsed > 5 and current_status == "Initializing":
        dep["status"] = "Deploying"
        dep["logs"].append(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Model artifact 'model.joblib' uploaded to platform bucket.")
        dep["logs"].append(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Allocating dedicated compute node ({dep['instance']})...")
        dep["logs"].append(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [INFO] Starting prediction microservice container inside Kubernetes pod...")
        logger.info(f"Deployment {deployment_id} transition from Initializing -> Deploying.")
        
    return dep

@app.get("/api/logs")
async def get_system_logs(lines: int = 50):
    """Exposes current server application logs for performance monitoring."""
    if not os.path.exists(LOG_FILE):
        return {"logs": ["No logs found."]}
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            all_lines = f.readlines()
            # return last N lines
            recent_lines = all_lines[-lines:]
            # clean newline characters
            recent_lines = [line.strip() for line in recent_lines]
            return {"logs": recent_lines}
    except Exception as e:
        return {"logs": [f"Error reading server logs: {str(e)}"]}
