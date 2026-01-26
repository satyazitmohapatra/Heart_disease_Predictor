"""
Heart Disease Prediction Model Training Script
Trains a Random Forest classifier and saves the model for web app use
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load the dataset
print("Loading dataset...")
df = pd.read_csv('Heart_Disease_Prediction.csv')

print(f"Dataset shape: {df.shape}")
print(f"Columns: {list(df.columns)}")

# Encode the target variable
le = LabelEncoder()
df['Heart Disease'] = le.fit_transform(df['Heart Disease'])  # Absence=0, Presence=1

# Features and target
X = df.drop('Heart Disease', axis=1)
y = df['Heart Disease']

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining set size: {len(X_train)}")
print(f"Test set size: {len(X_test)}")

# Train the model
print("\nTraining Random Forest Classifier...")
model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Absence', 'Presence']))

# Feature importance
print("\nFeature Importance:")
feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)
print(feature_importance.to_string(index=False))

# Save the model
joblib.dump(model, 'heart_disease_model.pkl')
print("\nModel saved as 'heart_disease_model.pkl'")

# Save feature names for reference
joblib.dump(list(X.columns), 'feature_names.pkl')
print("Feature names saved as 'feature_names.pkl'")
