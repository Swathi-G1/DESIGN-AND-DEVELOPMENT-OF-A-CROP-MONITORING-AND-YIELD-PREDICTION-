import pandas as pd
import joblib


model = joblib.load("yield_model.pkl")


cols = ['timestamp','temperature_C','humidity_%','soil_moisture_%','soil_pH']


sensor_data = pd.read_csv("sensor_data.csv", names=cols)


numeric_cols = ['temperature_C','humidity_%','soil_moisture_%','soil_pH']
for col in numeric_cols:
    sensor_data[col] = pd.to_numeric(sensor_data[col], errors='coerce')

sensor_data['rainfall_mm'] = 0
sensor_data['sunlight_hours'] = 7
sensor_data['crop_type'] = 'Wheat'  # default


sensor_data['crop_type_encoded'] = sensor_data['crop_type'].astype('category').cat.codes


X_sensor = sensor_data[['temperature_C','humidity_%','soil_moisture_%','soil_pH',
                        'rainfall_mm','sunlight_hours','crop_type_encoded']]


sensor_data['predicted_yield_kg_per_hectare'] = model.predict(X_sensor)


suggestions = []
for _, row in sensor_data.iterrows():
    advice = []
    if row['soil_moisture_%'] < 30:
        advice.append("Increase irrigation")
    if row['soil_pH'] < 6:
        advice.append("Soil too acidic – add lime")
    elif row['soil_pH'] > 7.5:
        advice.append("Soil too alkaline – adjust pH")
    suggestions.append(", ".join(advice) if advice else "All conditions optimal")

sensor_data['suggestions'] = suggestions


sensor_data.to_csv("sensor_predictions.csv", index=False)

print(sensor_data[['timestamp','predicted_yield_kg_per_hectare','suggestions']])
