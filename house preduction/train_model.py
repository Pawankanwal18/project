"""
House Price Prediction - Model Training Script
Objective: Train a linear regression model to predict house prices
"""

import numpy as np
import pandas as pd
import pickle
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import os

# Create models directory if it doesn't exist
os.makedirs('models', exist_ok=True)

print("=" * 70)
print("HOUSE PRICE PREDICTION - MODEL TRAINING")
print("=" * 70)

# Step 1: Load Dataset
print("\n[STEP 1] Loading Boston Housing Dataset...")
try:
    # Try to load Boston Housing dataset from sklearn
    data = fetch_openml('boston', version=1, as_frame=True, parser='auto')
    df = data.frame
    print(f"✓ Dataset loaded successfully!")
    print(f"  Shape: {df.shape}")
except:
    # Alternative: Create sample housing data if Boston dataset not available
    print("⚠ Boston dataset not available, creating sample housing data...")
    np.random.seed(42)
    n_samples = 506
    df = pd.DataFrame({
        'CRIM': np.random.uniform(0.01, 89, n_samples),
        'ZN': np.random.uniform(0, 100, n_samples),
        'INDUS': np.random.uniform(0.5, 28, n_samples),
        'CHAS': np.random.choice([0, 1], n_samples),
        'NOX': np.random.uniform(0.4, 0.9, n_samples),
        'RM': np.random.uniform(3.5, 9, n_samples),
        'AGE': np.random.uniform(2, 100, n_samples),
        'DIS': np.random.uniform(1, 12, n_samples),
        'RAD': np.random.choice([1, 2, 3, 5, 8, 24], n_samples),
        'TAX': np.random.uniform(187, 711, n_samples),
        'PTRATIO': np.random.uniform(12.6, 22, n_samples),
        'B': np.random.uniform(0.32, 396.9, n_samples),
        'LSTAT': np.random.uniform(2, 38, n_samples),
        'MEDV': np.random.uniform(5, 50, n_samples)
    })

# Step 2: Explore Data
print("\n[STEP 2] Exploring Data Distributions...")
print("\nDataset Info:")
print(df.info())
print("\nFirst few rows:")
print(df.head())
print("\nStatistical Summary:")
print(df.describe())
print("\nMissing Values:")
print(df.isnull().sum())

# Step 3: Data Preprocessing
print("\n[STEP 3] Data Preprocessing...")

# Separate features and target
# Handle different possible target column names
target_col = 'MEDV' if 'MEDV' in df.columns else df.columns[-1]
X = df.drop(columns=[target_col])
y = df[target_col]

# Select only the most important features for prediction
important_features = ['RM', 'LSTAT', 'PTRATIO', 'NOX', 'AGE', 'CHAS']
# Use only features that exist in the dataset
available_features = [feat for feat in important_features if feat in X.columns]
X = X[available_features]
print(f"✓ Selected features: {list(X.columns)}")

print(f"✓ Features shape: {X.shape}")
print(f"✓ Target shape: {y.shape}")

# Convert categorical columns to numeric
for col in X.columns:
    if X[col].dtype == 'category' or X[col].dtype == 'object':
        X[col] = X[col].astype('int64')

# Handle missing values (if any) - using numeric_only for mean
X = X.fillna(X.mean(numeric_only=True))
y = y.fillna(y.mean())

# Step 4: Split Data
print("\n[STEP 4] Splitting Data into Train/Test Sets...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"✓ Training set: {X_train.shape}")
print(f"✓ Test set: {X_test.shape}")

# Step 5: Normalize Features
print("\n[STEP 5] Normalizing Features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("✓ Features normalized using StandardScaler")

# Step 6: Train Model
print("\n[STEP 6] Training Linear Regression Model...")
model = LinearRegression()
model.fit(X_train_scaled, y_train)
print("✓ Model trained successfully!")

# Step 7: Make Predictions
print("\n[STEP 7] Making Predictions...")
y_train_pred = model.predict(X_train_scaled)
y_test_pred = model.predict(X_test_scaled)
print("✓ Predictions completed!")

# Step 8: Evaluate Model
print("\n[STEP 8] Evaluating Model Performance...")
print("\n📊 METRICS:")
print("-" * 70)

# Training metrics
train_mse = mean_squared_error(y_train, y_train_pred)
train_rmse = np.sqrt(train_mse)
train_mae = mean_absolute_error(y_train, y_train_pred)
train_r2 = r2_score(y_train, y_train_pred)

print(f"\nTraining Set Metrics:")
print(f"  Mean Squared Error (MSE):     {train_mse:.4f}")
print(f"  Root Mean Squared Error (RMSE): {train_rmse:.4f}")
print(f"  Mean Absolute Error (MAE):    {train_mae:.4f}")
print(f"  R² Score:                     {train_r2:.4f}")

# Test metrics
test_mse = mean_squared_error(y_test, y_test_pred)
test_rmse = np.sqrt(test_mse)
test_mae = mean_absolute_error(y_test, y_test_pred)
test_r2 = r2_score(y_test, y_test_pred)

print(f"\nTest Set Metrics:")
print(f"  Mean Squared Error (MSE):     {test_mse:.4f}")
print(f"  Root Mean Squared Error (RMSE): {test_rmse:.4f}")
print(f"  Mean Absolute Error (MAE):    {test_mae:.4f}")
print(f"  R² Score:                     {test_r2:.4f}")

# Feature importance (coefficients)
print(f"\n📈 Feature Importance (Coefficients):")
print("-" * 70)
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_
}).sort_values('Coefficient', ascending=False)
print(feature_importance.to_string())

# Step 9: Save Model and Scaler
print("\n[STEP 9] Saving Model and Scaler...")
with open('models/model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("✓ Model saved to 'models/model.pkl'")

with open('models/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)
print("✓ Scaler saved to 'models/scaler.pkl'")

# Save feature names for later use
with open('models/features.pkl', 'wb') as f:
    pickle.dump(X.columns.tolist(), f)
print("✓ Feature names saved to 'models/features.pkl'")

print("\n" + "=" * 70)
print("✅ MODEL TRAINING COMPLETED SUCCESSFULLY!")
print("=" * 70)
print("\nThe model is ready for deployment and can predict house prices.")
print("Use 'app.py' to run the web application.")
