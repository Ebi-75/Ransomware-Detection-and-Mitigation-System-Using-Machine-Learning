import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load the feature-engineered dataset
df = pd.read_csv("/content/final_feature_engineered_dataset.csv")  # Ensure correct filename

# Separate features and labels
X = df.drop(columns=['sha256', 'labels'])  # Drop non-feature columns
y = df['labels']

# Split into train (80%) & test (20%) sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize and train Random Forest model
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# Make predictions
y_pred = rf_model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"✅ Model Accuracy: {accuracy:.4f}")
print("\n📌 Classification Report:\n", classification_report(y_test, y_pred))

# Save the trained model
import joblib
joblib.dump(rf_model, "random_forest_model.pkl")
print("✅ Model saved as random_forest_model.pkl")
