# 🏠 House Price Prediction ML Application

A complete machine learning application that predicts house prices using Linear Regression. This project demonstrates essential data science and ML deployment skills with a production-ready web interface.

## 📋 Project Overview

This application predicts house prices based on features such as:
- Crime rate
- Residential land percentage
- Industrial area percentage
- Proximity to Charles River
- Nitric oxide concentration
- Average number of rooms
- Building age
- Distance to employment centers
- Highway accessibility
- Tax rate
- Pupil-teacher ratio
- Black population percentage
- Lower status population percentage

## 🎯 Objectives

✓ Load and explore housing dataset
✓ Handle missing data and perform preprocessing
✓ Normalize input features
✓ Split data into train/test sets
✓ Train Linear Regression model
✓ Evaluate with MSE, RMSE, MAE, and R² metrics
✓ Deploy as web application
✓ Enable user input for price predictions

## 🛠 Technologies

- **Backend:** Python, Flask
- **ML Libraries:** Scikit-learn, NumPy, Pandas
- **Frontend:** HTML, CSS, JavaScript
- **Data Persistence:** Pickle

## 📦 Installation

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Train the Machine Learning Model

```bash
python train_model.py
```

This command will:
- Load the Boston Housing dataset
- Explore data distributions
- Handle missing values
- Normalize features
- Train the Linear Regression model
- Evaluate model performance
- Save the model and scaler to the `models/` directory

Output will include metrics like MSE, RMSE, MAE, and R² Score.

## 🚀 Running the Application

### Start the Web Server

```bash
python app.py
```

The flask server will start on `http://localhost:5000`

### Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

## 💡 How to Use

1. **Enter House Features:** Fill in the form with house characteristics (e.g., number of rooms, age, location factors)
2. **Click Predict:** Submit the form to get a price prediction
3. **View Result:** The predicted house price will be displayed in thousands of dollars

## 📊 Model Performance

The Linear Regression model is evaluated using standard metrics:

- **MSE (Mean Squared Error):** Average squared prediction error
- **RMSE (Root Mean Squared Error):** Square root of MSE, in target units
- **MAE (Mean Absolute Error):** Average absolute prediction error
- **R² Score:** Proportion of variance explained (0-1 scale)

## 📁 Project Structure

```
project_file/
├── app.py                  # Flask web application
├── train_model.py          # Model training script
├── requirements.txt        # Python dependencies
├── models/                 # Trained model and scaler
│   ├── model.pkl          # Trained Linear Regression model
│   ├── scaler.pkl         # Feature scaler
│   └── features.pkl       # Feature names list
├── templates/             # HTML templates
│   ├── index.html         # Prediction page
│   └── about.html         # About page
└── static/                # Static files
    ├── style.css          # Stylesheet
    └── script.js          # Frontend JavaScript
```

## 🔧 Key Scripts

### train_model.py
Handles all ML pipeline tasks:
- Data loading from Boston Housing dataset
- Exploratory data analysis (EDA)
- Feature preprocessing and normalization
- Train/test split
- Model training
- Performance evaluation
- Model persistence

### app.py
Flask web application with:
- Route handlers for web pages
- REST API endpoints for predictions
- Error handling
- CORS support
- Model loading and inference

## 📈 Features

✨ **User-Friendly Interface**
- Intuitive form with labeled inputs
- Real-time validation
- Clear result display

✨ **Production-Ready**
- Proper error handling
- Input validation
- Model persistence
- Clean code structure

✨ **Comprehensive Logging**
- Training progress output
- Prediction details
- Error messages

## 🎓 Skills Demonstrated

### Data Science
- Tabular data handling (Pandas)
- Exploratory Data Analysis (EDA)
- Feature engineering and normalization
- Train/test splitting
- Model evaluation

### Machine Learning
- Regression modeling
- Linear Regression
- Feature scaling (StandardScaler)
- Model persistence (Pickle)

### Software Engineering
- Web application development (Flask)
- RESTful API design
- Frontend development (HTML/CSS/JS)
- Error handling
- Code organization

### Deployment
- Model serialization
- Web service creation
- Environment management
- Production-ready code

## 📝 Sample Predictions

Here's an example of how to use the predictor:

**Input Features:**
- Crime Rate: 0.5
- Residential Land: 30%
- Industrial: 10%
- Charles River: No (0)
- NOX: 0.5
- Rooms: 6.5
- Age: 50%
- Distance: 5 miles
- Highway: 5
- Tax: 400
- Pupil-Teacher Ratio: 18
- Black Population: 350
- Lower Status: 15%

**Output:**
Predicted Price: ~$24.50k

## 🐛 Troubleshooting

### Model Not Found
If you get a "Model not loaded" error:
1. Run `python train_model.py` to train the model
2. Refresh the web page

### Port Already in Use
If port 5000 is already in use:
1. Edit `app.py` and change the port number
2. Restart the server

### Missing Dependencies
If you get import errors:
1. Run `pip install -r requirements.txt` again
2. Verify Python version is 3.7+

## 📚 Learning Resources

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Linear Regression Theory](https://en.wikipedia.org/wiki/Linear_regression)

## 🤝 Contributing

Feel free to enhance the project with:
- Additional features
- Different regression algorithms
- Improved UI/UX
- Better error messages
- Additional evaluation metrics

## 📄 License

This project is created for educational purposes.

## ✅ Verification Checklist

- [x] Dataset loading and exploration
- [x] Data preprocessing and normalization
- [x] Train/test splitting
- [x] Model training
- [x] Performance evaluation (MSE, RMSE, MAE, R²)
- [x] Model persistence
- [x] Web application deployment
- [x] User input interface
- [x] Price prediction API
- [x] Error handling
- [x] Documentation

---

**Ready to Deploy! 🚀**

For any questions or improvements, enhance the scripts and redeploy.
