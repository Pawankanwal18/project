# Project Files Documentation

## Overview
This document describes all files in the House Price Prediction project.

## 🚀 Executable Files (Windows Users)

### setup.bat
- **Purpose:** Initial project setup
- **What it does:**
  - Creates Python virtual environment
  - Installs all required dependencies
  - Configures the project
- **How to use:** Double-click or run in Command Prompt
- **Run this:** First time only

### train.bat
- **Purpose:** Train the machine learning model
- **What it does:**
  - Loads Boston Housing dataset
  - Preprocesses data
  - Trains Linear Regression model
  - Evaluates performance
  - Saves model files
- **How to use:** Double-click or run in Command Prompt
- **Run this:** After setup.bat, before run_app.bat

### run_app.bat
- **Purpose:** Start the Flask web application
- **What it does:**
  - Verifies model exists
  - Starts Flask server
  - Opens browser to http://localhost:5000
- **How to use:** Double-click or run in Command Prompt
- **Run this:** After model is trained

## 💻 Python Files

### train_model.py
- **Purpose:** Machine Learning Model Training Script
- **Features:**
  - Loads Boston Housing dataset using scikit-learn
  - Performs exploratory data analysis (EDA)
  - Handles missing values and categorical features
  - Normalizes features using StandardScaler
  - Splits data into train/test sets (80/20)
  - Trains Linear Regression model
  - Evaluates using MSE, RMSE, MAE, R²
  - Saves model, scaler, and feature names
- **Input:** Boston Housing dataset
- **Output:** 
  - models/model.pkl (trained model)
  - models/scaler.pkl (feature scaler)
  - models/features.pkl (feature names)
  - Console output with metrics

### app.py
- **Purpose:** Flask Web Application & REST API
- **Features:**
  - Web routes for HTML pages
  - REST API endpoints
  - Model loading and inference
  - Error handling and validation
  - JSON request/response handling
- **Routes:**
  - GET / → Main prediction page
  - GET /about → Information page
  - GET /api/features → List of features as JSON
  - POST /api/predict → Make predictions
- **Dependencies:** Flask, pickle, numpy

## 📄 Configuration Files

### requirements.txt
- **Purpose:** Python package dependencies
- **Content:**
  - Flask==2.3.3 (Web framework)
  - scikit-learn==1.5.0 (ML library)
  - numpy==1.26.4 (Numerical computing)
  - pandas==2.2.0 (Data manipulation)
  - Werkzeug==2.3.7 (WSGI utilities)

## 📝 Documentation Files

### README.md
- **Purpose:** Complete project documentation
- **Content:**
  - Project overview
  - Installation instructions
  - Usage guide
  - Project structure
  - Model performance metrics
  - Troubleshooting guide
  - Skills demonstrated
  - Learning resources

### QUICKSTART.md
- **Purpose:** Quick reference guide for Windows users
- **Content:**
  - 3-step quick start
  - How to use the application
  - File structure
  - Troubleshooting
  - Batch file explanations

### FILES.md
- **Purpose:** This file - documentation of all project files

## 🎨 Frontend Files

### templates/index.html
- **Purpose:** Main prediction page
- **Features:**
  - Form for user input
  - Feature fields generated dynamically
  - Result display section
  - Error message display
  - Info section about the predictor
  - Navigation bar

### templates/about.html
- **Purpose:** About and information page
- **Content:**
  - Project overview
  - How the system works
  - Model performance metrics
  - Technical skills demonstrated
  - Technologies used
  - Instructions
  - Evaluation metrics explanation
  - Learning outcomes

### static/style.css
- **Purpose:** Styling for web interface
- **Features:**
  - Responsive design
  - Professional color scheme
  - Navigation styling
  - Form styling
  - Result card styling
  - Error message styling
  - About page styling
  - Mobile-friendly layout
  - Print styles

### static/script.js
- **Purpose:** Frontend JavaScript functionality
- **Features:**
  - Dynamic form field generation
  - Form submission handling
  - API communication
  - Result display and formatting
  - Error handling
  - Loading states
  - Smooth scrolling
  - Input validation

## 📁 Model/Data Directory

### models/
**Directory containing trained ML models** (created after running train_model.py)

#### models/model.pkl
- **Purpose:** Trained Linear Regression model
- **Created by:** train_model.py
- **Size:** ~1-2 KB
- **Used by:** app.py for predictions

#### models/scaler.pkl
- **Purpose:** Feature normalization transformer
- **Created by:** train_model.py
- **Size:** ~1 KB
- **Used by:** app.py to normalize input features
- **Type:** StandardScaler object

#### models/features.pkl
- **Purpose:** List of feature names in correct order
- **Created by:** train_model.py
- **Size:** <1 KB
- **Content:** ['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT']
- **Used by:** app.py and script.js

## 📂 Directory Structure

```
project_file/
├── setup.bat                    # Initial setup script
├── train.bat                    # Train model script
├── run_app.bat                  # Run web app script
├── train_model.py               # Training script
├── app.py                       # Flask application
├── requirements.txt             # Dependencies
├── README.md                    # Full documentation
├── QUICKSTART.md               # Windows quick start
├── FILES.md                    # This file
├── models/                     # ML Models (created after training)
│   ├── model.pkl              # Trained model
│   ├── scaler.pkl             # Feature scaler
│   └── features.pkl           # Feature names
├── templates/                  # HTML pages
│   ├── index.html             # Main page
│   └── about.html             # About page
├── static/                     # CSS & JavaScript
│   ├── style.css              # Styling
│   └── script.js              # Frontend logic
└── .venv/                      # Virtual environment (created by setup.bat)
```

## 🔄 Workflow

1. **User runs setup.bat**
   - Creates .venv directory
   - Installs dependencies

2. **User runs train.bat**
   - Executes train_model.py
   - Creates models/ directory with three .pkl files

3. **User runs run_app.bat**
   - Executes app.py
   - Loads models from models/
   - Starts Flask server on localhost:5000

4. **User opens browser**
   - HTML/CSS/JS loaded from templates/ and static/
   - JavaScript makes API calls to app.py

5. **User submits form**
   - JavaScript collects input
   - Makes POST request to /api/predict
   - Flask calls model.predict()
   - Uses scaler to normalize input
   - Returns JSON with prediction

## 📊 Data Flow

```
Input (User Form)
       ↓
script.js (validation)
       ↓
POST /api/predict (JSON)
       ↓
app.py (validate input)
       ↓
scaler.pkl (normalize features)
       ↓
model.pkl (predict)
       ↓
JSON Response (price)
       ↓
script.js (display result)
       ↓
index.html (show to user)
```

## 🔐 File Permissions

All Python files are executable and should work with standard permissions.
Batch files may need "Run as Administrator" on some systems.

## 💾 File Sizes (Typical)

- train_model.py: ~5 KB
- app.py: ~4 KB
- script.js: ~4 KB
- style.css: ~8 KB
- templates/index.html: ~3 KB
- templates/about.html: ~5 KB
- models/model.pkl: ~1 KB
- models/scaler.pkl: ~1 KB
- models/features.pkl: <1 KB
- Total (without venv): ~50 KB
- Virtual environment: ~200-300 MB

## ✅ File Checklist

Before running the application, ensure these files exist:

- [ ] setup.bat
- [ ] train.bat
- [ ] run_app.bat
- [ ] train_model.py
- [ ] app.py
- [ ] requirements.txt
- [ ] README.md
- [ ] QUICKSTART.md
- [ ] templates/index.html
- [ ] templates/about.html
- [ ] static/style.css
- [ ] static/script.js

After running setup.bat and train.bat:
- [ ] .venv/ (directory)
- [ ] models/model.pkl
- [ ] models/scaler.pkl
- [ ] models/features.pkl

## 🔧 Modifying Files

### To add new features to predict:
- Edit train_model.py (data loading section)
- Retrain the model using train.bat
- Update templates/about.html (feature list)

### To change the model algorithm:
- Edit train_model.py (replace LinearRegression)
- Retrain using train.bat
- Update README.md (model description)

### To change web styling:
- Edit static/style.css
- No retraining needed
- Changes appear after page refresh

### To add new web pages:
- Create new HTML in templates/
- Create new route in app.py
- Reference in navigation

## 📝 Notes

- All Python dependencies are specified in requirements.txt
- Model is deterministic due to random_state=42
- Results are consistent across runs
- Predictions are in thousands of dollars
- All timestamps in this documentation are as of Feb 6, 2026

## 🎓 Educational Value

These files demonstrate:
- Professional ML project structure
- Data preprocessing pipeline
- Model training and evaluation
- Web application deployment
- Frontend/Backend integration
- RESTful API design
- Error handling
- Code documentation

---

**Last Updated:** February 6, 2026
**Version:** 1.0
**Status:** Production Ready
