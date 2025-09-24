# 🏥 Insurance Charges Prediction - Linear Regression Model

A machine learning project that predicts insurance charges based on personal and demographic factors using Linear Regression. The project includes both a Jupyter notebook for model development and a Flask web application for interactive predictions.

## 📋 Table of Contents
- [Overview](#overview)
- [Dataset](#dataset)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Model Performance](#model-performance)
- [Web Application](#web-application)
- [File Structure](#file-structure)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)

## 🔍 Overview

This project analyzes insurance charges data to build a predictive model that can estimate insurance costs based on various factors such as age, BMI, smoking status, number of children, gender, and region. The model uses Linear Regression and includes comprehensive data preprocessing, exploratory data analysis, and outlier removal.

## 📊 Dataset

The project uses an insurance dataset containing the following features:

- **age**: Age of the insured person
- **sex**: Gender of the insured person (male/female)
- **bmi**: Body Mass Index of the insured person
- **children**: Number of children/dependents covered by insurance
- **smoker**: Whether the person is a smoker (yes/no)
- **region**: Geographic region (northeast, northwest, southeast, southwest)
- **charges**: Insurance charges (target variable)

## ✨ Features

### Data Analysis & Preprocessing
- ✅ Comprehensive Exploratory Data Analysis (EDA)
- ✅ Missing value detection and handling
- ✅ Duplicate row removal
- ✅ Outlier detection and removal using IQR method
- ✅ Feature encoding (Label Encoding & One-Hot Encoding)
- ✅ Data scaling using RobustScaler

### Machine Learning
- ✅ Linear Regression model implementation
- ✅ Train-test split for model validation
- ✅ Model performance evaluation (MSE, R²)
- ✅ Model and scaler persistence using joblib

### Web Interface
- ✅ Interactive Flask web application
- ✅ User-friendly HTML forms for input
- ✅ Real-time predictions
- ✅ Responsive design with CSS styling

## 🚀 Installation

### Prerequisites
- Python 3.7+
- pip package manager

### Required Libraries
```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn flask joblib
```

### Clone the Repository
```bash
git clone <your-repository-url>
cd "Linear Regression"
```

## 📖 Usage

### 1. Run the Jupyter Notebook
```bash
jupyter notebook notebook.ipynb
```

Execute all cells to:
- Load and explore the dataset
- Perform data preprocessing
- Train the Linear Regression model
- Save the trained model and scaler

### 2. Start the Web Application
```bash
python app.py
```

Then open your browser and navigate to `http://127.0.0.1:5000`

### 3. Make Predictions
Fill in the form with the following information:
- Age (18-100)
- Gender (Male/Female)
- BMI (10-50)
- Number of Children (0-10)
- Smoking Status (Yes/No)
- Region (Northeast/Northwest/Southeast/Southwest)

Click "Predict Charges" to get your insurance cost estimate.

## 📈 Model Performance

The Linear Regression model achieves:
- **Mean Squared Error (MSE)**: Calculated after training
- **R-squared (R²)**: Indicates the proportion of variance explained by the model

*Note: Actual performance metrics will be displayed when you run the notebook.*

## 🌐 Web Application

### Features
- Clean, responsive web interface
- Form validation for user inputs
- One-hot encoding handling for categorical variables
- Error handling and user feedback
- Professional styling with gradients and animations

### Pages
1. **Home Page (`/`)**: Input form for user data
2. **Results Page (`/predict`)**: Displays prediction results and input summary
3. **Error Page**: Handles any prediction errors gracefully

## 📁 File Structure

```
Linear Regression/
│
├── notebook.ipynb              # Main Jupyter notebook for model development
├── app.py                     # Flask web application
├── insurance.csv              # Dataset (place your dataset here)
├── linear_regression_model.pkl # Saved trained model
├── scaler.pkl                 # Saved fitted scaler
├── README.md                  # Project documentation
│
├── templates/                 # HTML templates for Flask app
│   ├── index.html            # Main input form
│   ├── result.html           # Results display page
│   └── error.html            # Error handling page
│
└── static/                    # Static files for web app
    └── style.css             # CSS styling
```

## 🛠️ Technologies Used

### Data Science & ML
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib & seaborn**: Data visualization
- **plotly**: Interactive visualizations
- **scikit-learn**: Machine learning algorithms and preprocessing

### Web Development
- **Flask**: Web framework for Python
- **HTML5**: Structure for web pages
- **CSS3**: Styling and responsive design
- **JavaScript**: Client-side interactivity

### Model Persistence
- **joblib**: Model serialization and loading

## 📊 Data Preprocessing Steps

1. **Data Loading**: Load insurance dataset from CSV
2. **Exploratory Data Analysis**: Visualize distributions and relationships
3. **Data Cleaning**: 
   - Remove duplicate rows
   - Handle missing values (none found)
4. **Outlier Treatment**: Remove BMI outliers using IQR method
5. **Feature Encoding**:
   - Label encoding for binary features (sex, smoker)
   - One-hot encoding for region feature
6. **Feature Scaling**: Apply RobustScaler to handle outliers better
7. **Train-Test Split**: 80% training, 20% testing

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 📧 Contact

For questions or suggestions, please feel free to reach out!

---

**Happy Predicting! 🎯**
