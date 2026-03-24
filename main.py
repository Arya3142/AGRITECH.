from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Try importing safely
try:
    from utils import load_data, filter_commodity
    from model import train_and_predict
except Exception as e:
    print("IMPORT ERROR:", e)

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load dataset safely
try:
    df = load_data()
    print("Dataset loaded successfully ✅")
except Exception as e:
    print("DATA LOADING ERROR:", e)
    df = None


@app.get("/")
def home():
    return {"message": "API Running 🚀"}


@app.get("/predict")
def predict(commodity: str = "Tomato"):
    if df is None:
        return {"error": "Dataset not loaded"}

    try:
        data = filter_commodity(df, commodity)

        if data is None:
            return {"error": "Commodity not found"}

        current_price, predictions = train_and_predict(data)

        trend = "📈 Increasing" if predictions[-1] > current_price else "📉 Decreasing"

        return {
            "commodity": commodity,
            "current_price": float(current_price),
            "trend": trend,
            "days": [f"Day {i+1}" for i in range(5)],
            "predicted_prices": [round(float(p), 2) for p in predictions]
        }

    except Exception as e:
        return {"error": str(e)}