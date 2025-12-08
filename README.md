# ✈️ Flight Delay Prediction - Complete Solution

A machine learning-powered web application that predicts flight delays. Built with Python, Flask, and vanilla JavaScript.

---

## 🎯 What This Solution Does

Users can:
- Select a **day of the week** (Monday-Sunday)
- Choose a **destination airport** (70 airports available)
- Get the **probability** of their flight being delayed by more than 15 minutes
- See **color-coded risk levels** (Green/Yellow/Red)

---

## 🏗️ Architecture

```
┌─────────────────┐     HTTP      ┌─────────────────┐     Pickle    ┌─────────────────┐
│                 │   Requests    │                 │     Model     │                 │
│   Web Browser   │ ────────────► │   Flask API     │ ◄───────────► │   ML Model      │
│   (index.html)  │               │   (app.py)      │               │   (model.pkl)   │
│                 │ ◄──────────── │                 │               │                 │
└─────────────────┘  JSON Response└─────────────────┘               └─────────────────┘
        │                                 │
        │                                 │
        ▼                                 ▼
   User Interface                  airports.csv
   - Day Dropdown                  (70 airports)
   - Airport Dropdown
   - Prediction Display
```

---

## 📁 Project Structure

```
flight-delay-hackathon_solution/
├── data/
│   └── flights.csv              # 271,940 FAA flight records
├── manage-flight-data.ipynb     # Jupyter notebook (ML pipeline)
├── server/
│   ├── app.py                   # Flask REST API
│   ├── model.pkl                # Trained LogisticRegression model
│   ├── airports.csv             # Airport ID-name mapping (70 airports)
│   └── requirements.txt         # Python dependencies
└── client/
    └── index.html               # Web frontend
```

---

## 🧠 Machine Learning Pipeline

### Dataset
- **Source**: FAA flight data from 2013
- **Records**: 271,940 flights
- **Features Used**: `DayOfWeek`, `DestAirportID`
- **Target**: `ArrDel15` (1 = delayed >15 min, 0 = on time)

### Data Cleaning
1. Filled null values in `DepDel15` with 0
2. Removed outliers beyond 90th percentile for `ArrDelay`

### Model
- **Algorithm**: Logistic Regression
- **Accuracy**: 86.86%
- **Export Format**: Pickle (model.pkl)

---

## 🔌 API Endpoints

| Endpoint | Method | Description | Response |
|----------|--------|-------------|----------|
| `/` | GET | Health check | `{"message": "Flight Delay API", "status": "running"}` |
| `/health` | GET | Health status | `{"status": "healthy"}` |
| `/airports` | GET | List all airports | `[{"id": 10135, "name": "Albuquerque..."}, ...]` |
| `/predict` | GET | Get delay probability | `{"probability": 0.15, "day_of_week": 1, ...}` |

### Predict Endpoint Parameters
```
GET /predict?day_of_week=1&airport_id=10397
```
- `day_of_week`: 1-7 (Monday-Sunday)
- `airport_id`: Airport ID from /airports endpoint

---

## 🚀 How to Run

### 1. Start the Flask API
```bash
cd server
pip install -r requirements.txt
python app.py
```
Server runs at: http://localhost:5000

### 2. Start the Frontend
```bash
cd client
python -m http.server 8080
```
Frontend runs at: http://localhost:8080

### 3. Use the Application
1. Open http://localhost:8080 in your browser
2. Select a day of the week
3. Select a destination airport
4. Click "Predict Delay"
5. View the color-coded probability

---

## 🎨 Risk Level Colors

| Probability | Color | Risk Level |
|-------------|-------|------------|
| 0% - 30% | 🟢 Green | Low Risk |
| 30% - 60% | 🟡 Yellow | Medium Risk |
| 60% - 100% | 🔴 Red | High Risk |

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| Data Processing | pandas, numpy |
| Machine Learning | scikit-learn (LogisticRegression) |
| Visualization | matplotlib |
| API Server | Flask, Flask-CORS |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Model Serialization | pickle |

---

## 📊 Sample Prediction

**Request:**
```
GET http://localhost:5000/predict?day_of_week=5&airport_id=10397
```

**Response:**
```json
{
  "probability": 0.1847,
  "day_of_week": 5,
  "airport_id": 10397,
  "delayed": false
}
```

---

## ✅ Solution Complete

This solution demonstrates:
- ✅ Data exploration and cleaning with pandas
- ✅ Machine learning model training with scikit-learn  
- ✅ Model export/import with pickle
- ✅ REST API development with Flask
- ✅ Frontend development with HTML/CSS/JavaScript
- ✅ Full-stack integration

---

*Happy hacking! May your flights be on time! ✈️*
