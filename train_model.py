import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
df = pd.read_csv(r"D:\farm-dash\hardware\crop_dataset.csv")  # CSV in same folder

# Encode crop_type (categorical)
df['crop_type_encoded'] = df['crop_type'].astype('category').cat.codes

# Features and target (use exact CSV column names)
X = df[['temperature_C', 'humidity_%', 'soil_moisture_%', 'soil_pH', 'rainfall_mm', 'sunlight_hours', 'crop_type_encoded']]
y = df['yield_kg_per_hectare']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
score = model.score(X_test, y_test)
print(f"Model R^2 score: {score:.2f}")

# Save trained model
joblib.dump(model, "yield_model.pkl")
print("Model trained and saved as 'yield_model.pkl'")
