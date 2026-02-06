# 🏠 House Price Prediction - Quick Start Guide (Windows)

## ✅ Prerequisites

- **Python 3.7+** installed on your system
- **Windows 10/11** 

## 🚀 Quick Start (3 Steps)

### Step 1: Initial Setup (One Time Only)

Open Command Prompt in the project folder and run:

```bash
python -m venv .venv
.venv\Scripts\pip.exe install -r requirements.txt
```

Or simply double-click: **`setup.bat`**

### Step 2: Train the Model

Double-click: **`train.bat`**

This will:
- Load the Boston Housing dataset
- Explore data and handle preprocessing
- Train the Linear Regression model
- Save the model to the `models/` folder
- Display performance metrics

**Expected Output:**
```
✓ Dataset loaded successfully!
✓ Features normalized using StandardScaler
✓ Model trained successfully!
✓ Predictions completed!

Training Set Metrics:
  MSE: 21.64
  R² Score: 0.75
  
Test Set Metrics:
  MSE: 24.29
  R² Score: 0.67
```

### Step 3: Run the Web Application

Double-click: **`run_app.bat`**

This will:
- Start the Flask web server
- Open your default browser
- Display the prediction interface at `http://localhost:5000`

A new browser window should open automatically. If it doesn't:
1. Open your web browser
2. Go to: http://localhost:5000

## 📝 How to Use the Application

1. **Go to the Main Page** (http://localhost:5000)
   - You'll see a form with house features
   
2. **Fill in the House Features**
   - Crime Rate: 0.5
   - Residential Land: 30%
   - Industrial: 10%
   - Charles River: 0 (No) or 1 (Yes)
   - NOX Level: 0.5
   - Average Rooms: 6.5
   - Building Age: 50%
   - Distance to Work Centers: 5
   - Highway Access: 5
   - Tax Rate: 400
   - Pupil-Teacher Ratio: 18
   - Black Population: 350
   - Lower Status Population: 15%

3. **Click "Predict Price"**
   - The model will calculate the predicted price
   - Result shown in thousands of dollars

4. **View Results**
   - Predicted price displayed prominently
   - Contextual interpretation provided

## 💾 File Structure

```
project_file/
├── train.bat                # Run this to train the model
├── run_app.bat             # Run this to start the web app
├── setup.bat               # Initial Python setup
├── train_model.py          # Python training script
├── app.py                  # Flask web application
├── requirements.txt        # Python dependencies
├── README.md              # Full documentation
├── QUICKSTART.md          # This file
├── models/                # Saved ML models (created after training)
│   ├── model.pkl
│   ├── scaler.pkl
│   └── features.pkl
├── templates/             # HTML files
│   ├── index.html        # Main prediction page
│   └── about.html        # About page and info
└── static/               # CSS and JavaScript
    ├── style.css         # Styling
    └── script.js         # Form handling
```

## 🔧 Troubleshooting

### "Python is not recognized"
- Install Python from python.org
- Make sure to check "Add Python to PATH" during installation

### "Port 5000 already in use"
- Close other applications using port 5000
- Or edit `app.py` and change the port number

### "Model not found"
- Run `train.bat` first to train the model
- Wait for it to complete

### "Batch file won't run"
- Right-click the .bat file
- Select "Run as Administrator"
- Or open Command Prompt and type the full path to the file

### Slow Prediction
- Normal - the model processes 13 features through normalization and inference
- First prediction may be slightly slower

## 📊 Model Details

- **Algorithm:** Linear Regression
- **Dataset:** Boston Housing (506 samples)
- **Features:** 13 input features
- **Target:** House Price (in thousands of dollars)
- **Train/Test Split:** 80/20
- **Performance (Test Set):**
  - MSE: ~24.29
  - RMSE: ~4.93
  - R² Score: ~0.67

## 🌐 Accessing the Application

After running `run_app.bat`, access:
- **Main Page:** http://localhost:5000
- **About Page:** http://localhost:5000/about
- **API - Get Features:** http://localhost:5000/api/features
- **API - Make Prediction:** POST to http://localhost:5000/api/predict

## 🛑 Stopping the Application

Press `Ctrl+C` in the command prompt window to stop the Flask server.

## 📚 Advanced Usage

### Make Predictions Programmatically

```python
import requests
import json

# Prepare features
data = {
    'CRIM': 0.5,
    'ZN': 30,
    'INDUS': 10,
    'CHAS': 0,
    'NOX': 0.5,
    'RM': 6.5,
    'AGE': 50,
    'DIS': 5,
    'RAD': 5,
    'TAX': 400,
    'PTRATIO': 18,
    'B': 350,
    'LSTAT': 15
}

# Make request
response = requests.post('http://localhost:5000/api/predict', json=data)
result = response.json()

if result['success']:
    print(f"Predicted Price: ${result['prediction']}k")
else:
    print(f"Error: {result['error']}")
```

### Change Flask Settings

Edit `app.py` to modify:
- **Port:** Change `port=5000` to any available port
- **Debug Mode:** Change `debug=True` to `debug=False` for production
- **Host:** Change `host='0.0.0.0'` to `host='127.0.0.1'` for local only

## 🎓 Learning Resources

This project demonstrates:
- Data loading and preprocessing
- Feature normalization
- Train/test splitting
- Linear regression modeling
- Model evaluation metrics
- Web service deployment
- REST API design
- Frontend/Backend integration

## ✨ Features

✅ User-friendly web interface
✅ Real-time price predictions
✅ Feature validation
✅ Error handling
✅ REST API endpoints
✅ Responsive design
✅ Production-ready code

## 📞 Support

If issues occur:
1. Check the console output for error messages
2. Review the README.md for detailed documentation
3. Ensure Python 3.7+ is installed
4. Verify all dependencies are installed

## 🎉 You're Ready!

Your house price prediction application is fully functional and ready to use!

For detailed information, see **README.md**
