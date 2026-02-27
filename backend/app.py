from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from agent_logic import predict_stock
from database import create_table, save_prediction, get_all_predictions
import os

# Create FastAPI app
app = FastAPI(title="AI Agent Stock Prediction")

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure database table exists on startup
create_table()

# Serve frontend static files
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend")
app.mount("/frontend", StaticFiles(directory=FRONTEND_DIR), name="frontend")


# Prediction API
@app.post("/predict")
async def predict(data: dict):
    result = predict_stock(data)

    # Save to database
    save_prediction(result)

    return result


# History API
@app.get("/history")
async def history():
    return get_all_predictions()