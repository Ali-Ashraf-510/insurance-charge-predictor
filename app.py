from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
from sklearn.preprocessing import RobustScaler

app = Flask(__name__)

# Load the saved model
model = joblib.load('linear_regression_model.pkl')

# Initialize scaler (you'll need to save this too)
scaler = RobustScaler()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        age = float(request.form['age'])
        sex = int(request.form['sex'])  # 0 for female, 1 for male
        bmi = float(request.form['bmi'])
        children = int(request.form['children'])
        smoker = int(request.form['smoker'])  # 0 for no, 1 for yes
        region_northwest = int(request.form.get('region_northwest', 0))
        region_southeast = int(request.form.get('region_southeast', 0))
        region_southwest = int(request.form.get('region_southwest', 0))
        
        # Create feature array
        features = np.array([[age, sex, bmi, children, smoker, 
                            region_northwest, region_southeast, region_southwest]])
        
        # Scale features (Note: In practice, you should save the fitted scaler)
        # For now, we'll use the raw features
        prediction = model.predict(features)
        
        return render_template('result.html', 
                             prediction=round(prediction[0], 2),
                             age=age, sex='Male' if sex else 'Female',
                             bmi=bmi, children=children,
                             smoker='Yes' if smoker else 'No')
    
    except Exception as e:
        return render_template('error.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True)
