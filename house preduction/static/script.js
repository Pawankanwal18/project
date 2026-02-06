// House Price Prediction - Frontend JavaScript

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Load features and create form
    loadFeatures();
    
    // Set up form submission
    const form = document.getElementById('predictionForm');
    if (form) {
        form.addEventListener('submit', handlePrediction);
    }
});

// Load features from API and create form fields
async function loadFeatures() {
    try {
        const response = await fetch('/api/features');
        const data = await response.json();
        
        if (data.success) {
            createFormFields(data.features);
        } else {
            console.error('Failed to load features:', data.error);
        }
    } catch (error) {
        console.error('Error loading features:', error);
    }
}

// Create form fields dynamically based on features
function createFormFields(features) {
    const formFields = document.getElementById('formFields');
    if (!formFields) return;
    
    // Feature display names (human-readable)
    const featureLabels = {
        'CRIM': 'Crime Rate',
        'ZN': 'Residential Land %',
        'INDUS': 'Industrial %',
        'CHAS': 'Charles River (0/1)',
        'NOX': 'Nitric Oxide Level',
        'RM': 'Average Rooms',
        'AGE': 'Building Age %',
        'DIS': 'Distance to Work Centers',
        'RAD': 'Radial Highway Access',
        'TAX': 'Tax Rate',
        'PTRATIO': 'Pupil-Teacher Ratio',
        'B': 'Black Population %',
        'LSTAT': 'Lower Status Population %'
    };
    
    formFields.innerHTML = '';
    
    features.forEach(feature => {
        const label = featureLabels[feature] || feature;
        const formGroup = document.createElement('div');
        formGroup.className = 'flex flex-col';
        formGroup.innerHTML = `
            <label for="${feature}" class="font-semibold text-gray-700 mb-2 text-sm bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
                ${label}
            </label>
            <input 
                type="number" 
                id="${feature}" 
                name="${feature}" 
                step="0.01" 
                required 
                placeholder="Enter value"
                class="px-4 py-2 border-2 border-indigo-300 rounded-lg focus:outline-none focus:border-purple-500 focus:ring-2 focus:ring-purple-200 transition bg-white hover:border-indigo-400"
            >
        `;
        formFields.appendChild(formGroup);
    });
}

// Handle form submission and prediction
async function handlePrediction(event) {
    event.preventDefault();
    
    // Hide previous results and errors
    document.getElementById('resultSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
    
    // Show loading state
    const submitButton = event.target.querySelector('.btn-predict');
    const originalText = submitButton.textContent;
    submitButton.disabled = true;
    submitButton.innerHTML = '<span class="loading"></span> Predicting...';
    
    try {
        // Get form data dynamically
        const formData = new FormData(event.target);
        const data = {};
        
        // Collect all form values dynamically
        for (const [key, value] of formData) {
            data[key] = parseFloat(value) || 0;
        }
        
        // Make prediction request
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        // Restore button state
        submitButton.disabled = false;
        submitButton.textContent = originalText;
        
        if (result.success) {
            // Display result with both formats
            displayResult(result.prediction, result.price_dollars);
        } else {
            // Display error
            displayError(result.error || 'An error occurred during prediction');
        }
    } catch (error) {
        // Restore button state
        submitButton.disabled = false;
        submitButton.textContent = originalText;
        console.error('Error:', error);
        displayError('Error: ' + error.message);
    }
}

// Display prediction result
function displayResult(price, priceDollars) {
    const resultSection = document.getElementById('resultSection');
    const resultPrice = document.getElementById('resultPrice');
    const resultMessage = document.getElementById('resultMessage');
    
    // Display formatted price in actual dollars
    const dollarPrice = priceDollars || price * 1000;
    resultPrice.textContent = `$${(dollarPrice / 1000).toFixed(2)}k ($${dollarPrice.toLocaleString('en-US', {maximumFractionDigits: 0})})`;
    
    // Provide contextual message
    let message = `Based on the house features you provided, the predicted price is approximately $${(dollarPrice / 1000).toFixed(2)}k (or $${dollarPrice.toLocaleString('en-US', {maximumFractionDigits: 0})}).`;
    
    if (price < 15) {
        message += ' This appears to be a budget-friendly property.';
    } else if (price < 25) {
        message += ' This is a moderately priced property.';
    } else if (price < 35) {
        message += ' This is a higher-value property.';
    } else {
        message += ' This appears to be a premium property.';
    }
    
    resultMessage.textContent = message;
    resultSection.style.display = 'block';
    
    // Scroll to result
    resultSection.scrollIntoView({ behavior: 'smooth' });
}

// Display error message
function displayError(message) {
    const errorSection = document.getElementById('errorSection');
    const errorMessage = document.getElementById('errorMessage');
    
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    
    // Scroll to error
    errorSection.scrollIntoView({ behavior: 'smooth' });
}

// Provide sample values for testing
function fillSampleData() {
    document.getElementById('CRIM').value = 0.5;
    document.getElementById('ZN').value = 30;
    document.getElementById('INDUS').value = 10;
    document.getElementById('CHAS').value = 0;
    document.getElementById('NOX').value = 0.5;
    document.getElementById('RM').value = 6.5;
    document.getElementById('AGE').value = 50;
    document.getElementById('DIS').value = 5;
    document.getElementById('RAD').value = 5;
    document.getElementById('TAX').value = 400;
    document.getElementById('PTRATIO').value = 18;
    document.getElementById('B').value = 350;
    document.getElementById('LSTAT').value = 15;
}
