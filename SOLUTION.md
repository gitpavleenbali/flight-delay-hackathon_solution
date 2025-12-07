# ✈️ Flight Delay Prediction - Hackathon Solution

> **Complete end-to-end machine learning application** built with GitHub Copilot as an AI pair programmer

---

## 🎯 Project Overview

This application predicts the probability of a flight being delayed by more than 15 minutes based on:
- **Day of the week** (1 = Monday to 7 = Sunday)
- **Destination airport** (70 US airports)

The solution consists of three main components:
1. **Jupyter Notebook** - Data exploration, cleaning, and ML model training
2. **Flask API** - REST endpoints for predictions and airport data
3. **Web Frontend** - User-friendly interface for making predictions

---

## 📊 Dataset

**Source**: FAA Flight Records from 2013  
**Location**: `data/flights.csv`  
**Records**: 271,940 flights

### Key Columns Used

| Column | Type | Description |
|--------|------|-------------|
| `DayOfWeek` | int | 1 (Monday) to 7 (Sunday) |
| `DestAirportID` | int | Unique numeric ID for destination airport |
| `DestAirportName` | string | Full name of destination airport |
| `ArrDel15` | binary | **TARGET** - 1 = delayed >15 min, 0 = on time |
| `ArrDelay` | float | Minutes of arrival delay (negative = early) |

---

## 🛠️ Solution Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                            │
│                   http://localhost:8080                          │
│                    (client/index.html)                           │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        FLASK API                                 │
│                   http://localhost:5000                          │
│                    (server/app.py)                               │
│                                                                  │
│   GET /predict?day_of_week=1&airport_id=12892                   │
│   GET /airports                                                  │
│   GET /health                                                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     ML MODEL (Pickle)                            │
│                   (server/model.pkl)                             │
│                                                                  │
│   Algorithm: Logistic Regression                                 │
│   Features: DayOfWeek, DestAirportID                            │
│   Target: ArrDel15 (binary classification)                       │
│   Accuracy: 86.86%                                               │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
flight-delay-hackathon_solution/
│
├── 📓 manage-flight-data.ipynb    # Jupyter notebook for ML pipeline
│
├── 📂 data/
│   └── flights.csv                # Source dataset (271K records)
│
├── 📂 server/
│   ├── app.py                     # Flask API server
│   ├── model.pkl                  # Trained ML model
│   ├── airports.csv               # Airport ID-to-name mapping (70 airports)
│   └── requirements.txt           # Python dependencies
│
├── 📂 client/
│   └── index.html                 # Web frontend (HTML/CSS/JavaScript)
│
├── 📂 .github/
│   ├── copilot-instructions.md    # Copilot context for this project
│   ├── prompts/                   # Reusable prompt files
│   │   ├── explore-data.prompt.md
│   │   ├── build-model.prompt.md
│   │   └── create-api.prompt.md
│   └── agents/
│       └── flight-delay-assistant.md
│
├── 📂 .vscode/
│   ├── mcp.json                   # MCP server configuration
│   └── tools.json                 # Copilot tools configuration
│
├── 📂 content/                    # Hackathon chapter guides
│   ├── 0-get-started.md
│   ├── 1-create-model-data.md
│   ├── 2-create-api.md
│   └── 3-create-frontend.md
│
├── hackathon.md                   # Main hackathon instructions
├── copilot-tips.md               # GitHub Copilot best practices
├── environment.yml               # Conda environment file
└── SOLUTION.md                   # This file!
```

---

## 🔬 Machine Learning Pipeline

### Step 1: Data Loading
```python
df_flights = pd.read_csv('data/flights.csv')
# 271,940 records loaded
```

### Step 2: Data Cleaning
- **Null handling**: Filled `DepDel15` nulls with 0 (2,761 records)
- **Outlier removal**: Removed flights with `ArrDelay` > 90th percentile (38 minutes)
- **Result**: 245,381 clean records remaining

### Step 3: Feature Engineering
- **Features (X)**: `DayOfWeek`, `DestAirportID`
- **Target (y)**: `ArrDel15` (binary: 1 = delayed >15 min)

### Step 4: Model Training
```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(solver='lbfgs', max_iter=1000)
model.fit(X_train, y_train)
```

### Step 5: Model Evaluation
- **Train/Test Split**: 75% / 25%
- **Accuracy**: 86.86%
- **Confusion Matrix**:
  - True Negatives: 53,284
  - False Negatives: 8,062

### Step 6: Export Artifacts
```python
# Save model
pickle.dump(model, open('server/model.pkl', 'wb'))

# Save airports lookup
airports_df.to_csv('server/airports.csv', index=False)
```

---

## 🚀 API Endpoints

### `GET /`
Returns API info and available endpoints.

### `GET /health`
Health check endpoint.
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### `GET /airports`
Returns list of 70 airports sorted alphabetically.
```json
[
  {"id": 10140, "name": "Albuquerque International Sunport"},
  {"id": 10423, "name": "Austin - Bergstrom International"},
  ...
]
```

### `GET /predict`
Predicts flight delay probability.

**Parameters:**
- `day_of_week` (int): 1-7 (Monday-Sunday)
- `airport_id` (int): Destination airport ID

**Example Request:**
```
GET /predict?day_of_week=4&airport_id=12892
```

**Example Response:**
```json
{
  "day_of_week": 4,
  "airport_id": 12892,
  "certainty": 0.84,
  "delay": 0.16,
  "delay_percent": "16.0%"
}
```

---

## 🌐 Frontend Features

- **Responsive design** with gradient background
- **Two dropdowns**: Day of week and Destination airport
- **Real-time API connection status**
- **Color-coded risk levels**:
  - 🟢 **Green** (<15%): Low risk - flight likely on time
  - 🟡 **Yellow** (15-25%): Medium risk - some chance of delay
  - 🔴 **Red** (>25%): High risk - significant delay chance
- **Loading spinner** during prediction
- **Error handling** with user-friendly messages

---

## 📈 Key Insights from Data

### Delay Rate by Day of Week
| Day | Delay Rate |
|-----|-----------|
| Monday | 13.1% |
| Tuesday | 11.5% |
| Wednesday | 13.7% |
| **Thursday** | **16.0%** ← Highest |
| Friday | 14.7% |
| **Saturday** | **10.3%** ← Lowest |
| Sunday | 12.0% |

**Finding**: Thursday has the highest delay rate (16%), while Saturday has the lowest (10.3%).

---

## 🏃 How to Run

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Step 1: Install Dependencies
```bash
cd server
pip install -r requirements.txt
```

### Step 2: Run the Jupyter Notebook
Open `manage-flight-data.ipynb` and run all cells to:
- Train the model
- Export `model.pkl` and `airports.csv`

### Step 3: Start the Flask API
```bash
cd server
python app.py
```
API runs at: http://localhost:5000

### Step 4: Start the Frontend Server
```bash
cd client
python -m http.server 8080
```
Frontend runs at: http://localhost:8080

### Step 5: Test the Application
1. Open http://localhost:8080 in your browser
2. Select a day of week
3. Select a destination airport
4. Click "🔮 Predict Delay"
5. View the probability and risk level!

---

## 🔧 Technologies Used

| Component | Technology |
|-----------|------------|
| **Data Processing** | pandas, numpy |
| **Machine Learning** | scikit-learn (LogisticRegression) |
| **Visualization** | matplotlib |
| **API Framework** | Flask, Flask-CORS |
| **Frontend** | HTML5, CSS3, JavaScript (Vanilla) |
| **Model Serialization** | pickle |
| **AI Assistant** | GitHub Copilot |

---

## 🤖 GitHub Copilot Power-Ups Used

This solution leveraged several Copilot features:

1. **Custom Instructions** (`.github/copilot-instructions.md`)
   - Project-specific context for better suggestions

2. **Prompt Files** (`.github/prompts/`)
   - `#explore-data` - Data exploration assistance
   - `#build-model` - ML model building guidance
   - `#create-api` - API creation templates

3. **Custom Agent** (`.github/agents/flight-delay-assistant.md`)
   - Project-specific Q&A support

4. **MCP Server** (`.vscode/mcp.json`)
   - Extended file system capabilities

---

## ✅ Solution Checklist

- [x] Load and explore FAA flight dataset (271K records)
- [x] Clean data (handle nulls, remove outliers)
- [x] Train logistic regression model (86.86% accuracy)
- [x] Export model.pkl and airports.csv
- [x] Create Flask API with CORS
- [x] Implement /predict endpoint
- [x] Implement /airports endpoint
- [x] Create responsive web frontend
- [x] Add color-coded risk levels
- [x] Test end-to-end functionality

---

## 🎉 Congratulations!

You've successfully built an end-to-end ML-powered flight delay prediction application!

**Skills Demonstrated:**
- Data exploration and cleaning with pandas
- Machine learning with scikit-learn
- REST API development with Flask
- Frontend development with HTML/CSS/JavaScript
- AI-assisted coding with GitHub Copilot

---

*Built with ❤️ using GitHub Copilot as an AI pair programmer*
