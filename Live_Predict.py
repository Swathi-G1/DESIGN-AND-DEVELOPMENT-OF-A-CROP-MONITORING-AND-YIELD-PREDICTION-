from flask import Flask, request, jsonify
import joblib
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

model = joblib.load("yield_model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        
        required_cols = ["temperature_C", "humidity", "soil_moisture", "soil_pH", "crop_type"]
        for col in required_cols:
            if col not in data:
                return jsonify({"error": f"Missing field: {col}"}), 400

       
        df = pd.DataFrame([{
            "temperature_C": data["temperature_C"],
            "humidity_%": data["humidity"],
            "soil_moisture_%": data["soil_moisture"],
            "soil_pH": data["soil_pH"],
            "rainfall_mm": 0,
            "sunlight_hours": 7,
            "crop_type": data["crop_type"],
            "crop_type_encoded": 0 
        }])

        
        df["predicted_yield_kg_per_hectare"] = model.predict(df[[
            "temperature_C", "humidity_%", "soil_moisture_%", "soil_pH",
            "rainfall_mm", "sunlight_hours", "crop_type_encoded"
        ]])

       
        suggestions = []
        row = df.iloc[0]
        advice = []
        if row["soil_moisture_%"] < 30:
            advice.append("Increase irrigation")
        if row["soil_pH"] < 6:
            advice.append("Soil too acidic – add lime")
        elif row["soil_pH"] > 7.5:
            advice.append("Soil too alkaline – adjust pH")
        suggestions.append(", ".join(advice) if advice else "All conditions optimal")
        df["suggestions"] = suggestions

       
        return jsonify(df.iloc[0].to_dict())

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
