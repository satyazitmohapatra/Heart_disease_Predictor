<div align="center">

# ❤️ Heart Disease Prediction

### AI-Powered Health Risk Assessment System

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.8-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<p align="center">
  <img src="https://img.shields.io/badge/Accuracy-80%25-success?style=flat-square" alt="Model Accuracy">
  <img src="https://img.shields.io/badge/Status-Live-brightgreen?style=flat-square" alt="Status">
  <img src="https://img.shields.io/badge/Deployed-Render-blueviolet?style=flat-square" alt="Deployed on Render">
</p>

**🔬 Predict heart disease risk using Machine Learning with 13 clinical parameters**

[🚀 Live Demo](https://heart-disease-predictor.onrender.com) • [📖 Documentation](#-installation) • [🐛 Report Bug](https://github.com/satyajit-hobbies08/Heart_disease_Predictor/issues)

---

</div>

## 🎯 About The Project

A modern, production-ready web application that leverages **Machine Learning** to predict the likelihood of heart disease based on clinical parameters. Built with Flask, styled with modern CSS, and powered by a Random Forest classifier.

<div align="center">
  <img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" alt="line" width="100%">
</div>

## 🚀 Features

- **Machine Learning Model**: Random Forest classifier trained on heart disease dataset
- **Beautiful UI**: Modern, responsive design with gradient backgrounds and smooth animations
- **Real-time Predictions**: Instant risk assessment with probability scores
- **Detailed Recommendations**: Health recommendations based on prediction results
- **API Support**: RESTful API endpoint for programmatic access
- **Print-friendly**: Results page optimized for printing

## 📋 Dataset Features

The model uses the following clinical parameters:

| Feature | Description |
|---------|-------------|
| Age | Patient's age in years |
| Sex | Gender (1 = Male, 0 = Female) |
| Chest Pain Type | 1-4 (Typical Angina to Asymptomatic) |
| BP | Resting Blood Pressure (mm Hg) |
| Cholesterol | Serum Cholesterol (mg/dl) |
| FBS over 120 | Fasting Blood Sugar > 120 mg/dl |
| EKG Results | Electrocardiogram results (0-2) |
| Max HR | Maximum Heart Rate achieved |
| Exercise Angina | Exercise-induced angina (1 = Yes, 0 = No) |
| ST Depression | ST depression induced by exercise |
| Slope of ST | Slope of peak exercise ST segment |
| Number of Vessels Fluro | Number of major vessels colored by fluoroscopy (0-3) |
| Thallium | Thallium stress test results |

## 🛠️ Installation

1. **Activate the virtual environment**:
   ```bash
   # Windows
   .\venv\Scripts\Activate.ps1
   
   # Linux/Mac
   source venv/bin/activate
   ```

2. **Install dependencies** (if not already installed):
   ```bash
   pip install flask pandas scikit-learn joblib
   ```

3. **Train the model** (if model files don't exist):
   ```bash
   python train_model.py
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your browser** and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## 📁 Project Structure

```
Heart_Disease_Prediction Model/
├── venv/                    # Virtual environment
├── static/
│   └── style.css           # CSS styling
├── templates/
│   ├── index.html          # Main prediction form
│   └── result.html         # Results page
├── app.py                  # Flask web application
├── train_model.py          # Model training script
├── heart_disease_model.pkl # Trained model
├── feature_names.pkl       # Feature names
├── Heart_Disease_Prediction.csv  # Dataset
└── README.md               # This file
```

## 🔌 API Usage

### POST /api/predict

```json
{
    "age": 55,
    "sex": 1,
    "chest_pain_type": 4,
    "bp": 130,
    "cholesterol": 250,
    "fbs_over_120": 0,
    "ekg_results": 0,
    "max_hr": 140,
    "exercise_angina": 0,
    "st_depression": 1.5,
    "slope_of_st": 2,
    "num_vessels_fluro": 1,
    "thallium": 7
}
```

### Response

```json
{
    "success": true,
    "prediction": "Presence",
    "probability_absence": 35.0,
    "probability_presence": 65.0
}
```

## 📊 Model Performance

| Metric | Value |
|--------|-------|
| 🎯 **Algorithm** | Random Forest Classifier |
| 📈 **Accuracy** | ~80% |
| 📚 **Training Data** | 216 samples |
| 🧪 **Test Data** | 54 samples |
| 🔢 **Features** | 13 clinical parameters |

## ⚠️ Disclaimer

> **Note:** This application is for **educational purposes only**. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical decisions.

---

<div align="center">

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

**Satyajit**

[![GitHub](https://img.shields.io/badge/GitHub-satyajit--hobbies08-181717?style=for-the-badge&logo=github)](https://github.com/satyajit-hobbies08)

---

### ⭐ Star this repo if you found it helpful!

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" alt="line" width="100%">

**Made with ❤️ and Python**

</div>
