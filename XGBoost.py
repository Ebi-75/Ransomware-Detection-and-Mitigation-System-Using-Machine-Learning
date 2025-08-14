import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Load the feature-engineered dataset
df = pd.read_csv("/content/final_feature_selected_dataset.csv")  # Ensure this file is uploaded in Colab

# Separate features and labels
X = df.drop(columns=['sha256', 'labels'])  # Exclude non-feature columns
y = df['labels']

# Split into Train (80%) & Test (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Initialize and Train XGBoost Classifier
xgb_model = xgb.XGBClassifier(
    n_estimators=200,  # Number of trees (increase if needed)
    max_depth=6,       # Controls model complexity
    learning_rate=0.1, # Step size for updating model
    subsample=0.8,     # Prevents overfitting
    colsample_bytree=0.8,
    random_state=42
)
xgb_model.fit(X_train, y_train)

# Predictions
y_pred = xgb_model.predict(X_test)

# Model Evaluation
accuracy = accuracy_score(y_test, y_pred)
print(f"✅ XGBoost Model Accuracy: {accuracy:.4f}")

print("\n📌 Classification Report:")
print(classification_report(y_test, y_pred))
