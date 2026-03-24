# AgriPrice - Frontend & Backend Setup Guide

Your frontend and backend are now connected! Follow these steps to run the complete application.

## 📋 Prerequisites
- Python 3.8+
- Modern web browser (Chrome, Firefox, Edge, Safari)
- Both folders in the same directory

## 🚀 Quick Start

### Step 1: Start the Backend (FastAPI Server)

Open a terminal in the `agriculturcrops/backend/` folder and run:

```bash
# Make sure you have FastAPI and dependencies installed
pip install fastapi uvicorn pandas scikit-learn

# Start the local server
python -m uvicorn main:app --reload --port 8000
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

### Step 2: Start the Frontend (Open HTML Files)

You have two options:

#### Option A: Using Python's built-in server (Recommended)
Open another terminal in the `jit-hackathon-main/` folder:

```bash
# Python 3.7+
python -m http.server 8080

# Or Python 2
python -m SimpleHTTPServer 8080
```

Then open your browser and go to:
- **Index/Dashboard**: http://localhost:8080/index.html
- **Login Page**: http://localhost:8080/login.html
- **Dashboard**: http://localhost:8080/dashboard.html

#### Option B: Direct file open
Simply open the HTML files directly in your browser:
- Double-click `index.html` or `login.html`

## 📡 API Connection Details

- **Backend URL**: `http://localhost:8000`
- **Frontend Port**: `8080` (if using Python server) or file:// (direct open)

The frontend communicates with the backend at:
```
GET http://localhost:8000/predict?commodity=Tomato
```

## 🎯 Features

### Index Page (`index.html`)
- Select a commodity (Tomato, Onion, Potato, Wheat)
- Click "Run AI Model" to fetch predictions from your backend
- View the 5-day price forecast with trend analysis
- Displays current price, forecast price, and trend direction

### Login & Register Pages
- User authentication using localStorage
- Demo credentials:
  - **admin@agriprice.com** / admin123
  - **user@agriprice.com** / user123
  - **analyst@agriprice.com** / analyst123

### Dashboard Page (`dashboard.html`)
- Commodity price analytics
- Filter by state and commodity
- View KPIs and charts
- Export data to CSV

## ✅ Testing the Connection

1. Start the backend server (Step 1)
2. Open `index.html` in your browser
3. Select a commodity (e.g., "Tomato")
4. Click "Run AI Model"
5. You should see:
   - Current price from your model
   - Forecast price for next 5 days
   - Trend indicator (Bullish/Bearish)
   - A line chart with price trajectory

## 🔧 Troubleshooting

### "Failed to get prediction: Failed to fetch"
- ❌ Backend is not running
- ✅ **Solution**: Make sure you ran Step 1 and see the "Uvicorn running" message
- ✅ Backend should be running on `http://localhost:8000`

### "CORS Error" in browser console
- ❌ Your backend doesn't have CORS enabled
- ✅ **Solution**: Your backend (main.py) already has CORS enabled, but check that it's running

### Commodity not found / "error": "Commodity not found"
- ❌ Commodity name doesn't match backend data
- ✅ **Solution**: Check your data.csv for available commodities
- ✅ Current selector uses: Tomato, Onion, Potato, Wheat

### Can't access `.html` files when using Python server
- ❌ You're trying to access with `file://` protocol
- ✅ **Solution**: Use `http://localhost:8080` instead

## 📂 Project Structure

```
jit hackathon/
├── agriculturecrops/
│   ├── data.csv                    # Your commodity data
│   └── backend/
│       ├── main.py                 # FastAPI server (keep unchanged)
│       ├── model.py                # ML model logic
│       ├── utils.py                # Data utilities
│       ├── db_setup.py
│       ├── app.py
│       └── __pycache__/
│
└── jit-hackathon-main/
    ├── index.html                  # ✅ Main prediction page (UPDATED)
    ├── login.html                  # User login
    ├── register.html               # User registration
    ├── dashboard.html              # Analytics dashboard
    └── script.js                   # ✅ API helper functions (UPDATED)
```

## 📝 What Was Updated

### ✅ Frontend Changes (No Backend Changes)
1. **index.html**
   - Updated commodity selector values to match backend (Tomato, Onion, etc.)
   - Modified `runPrediction()` to call backend API
   - Added error handling and user feedback
   - Chart now displays real backend predictions

2. **script.js**
   - Updated `getPrediction()` to use correct API URL
   - Improved error handling and logging
   - Added `runCommodityPrediction()` helper function
   - Better documentation and comments

### No Changes To:
- ❌ Backend API (`backend/main.py`, `backend/model.py`, etc.)
- ❌ Database setup (`backend/db_setup.py`)
- ❌ Login/Register logic
- ❌ Dashboard sample data

## 🎓 API Reference

### GET /predict
Get price predictions for a commodity

**Request:**
```
GET http://localhost:8000/predict?commodity=Tomato
```

**Response:**
```json
{
  "commodity": "Tomato",
  "current_price": 45.50,
  "trend": "📈 Increasing",
  "days": ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5"],
  "predicted_prices": [45.50, 46.20, 47.10, 46.80, 48.30]
}
```

## 💡 Next Steps

1. **Add Real Data**: Update `data.csv` with actual commodity prices
2. **Improve Model**: Enhance the ML model in `backend/model.py`
3. **Deploy**: Host backend on a cloud service (AWS, Heroku, etc.)
4. **Database**: Replace localStorage with a real database (PostgreSQL, MongoDB)

## 🆘 Need Help?

- Check browser console (F12 → Console) for error messages
- Verify backend is running: Visit `http://localhost:8000/` in browser
- Check network tab (F12 → Network) to see API requests
- Ensure ports 8000 and 8080 are not in use

---

**Status**: ✅ Frontend and Backend Connected and Ready!
