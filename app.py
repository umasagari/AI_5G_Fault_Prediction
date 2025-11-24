from flask import Flask, request, jsonify

import joblib

import numpy as np

app = Flask(__name__)

model = joblib.load("model/fault_model.pkl")

scaler = joblib.load("model/scaler.pkl")

@app.route('/')

def home():

    return "AI Fault Prediction API is Running Successfully!"

@app.route('/predict', methods=['POST'])

def predict_fault():

    try:

        # Get JSON data from the request

        data = request.get_json()

        # Extract values in order

        features = np.array([[ 

            data['latency'],

            data['throughput'],

            data['packet_loss'],

            data['rsrp'],

            data['rsrq'],

            data['jitter']

        ]])

        

        # Scale the input features

        scaled = scaler.transform(features)

        # Make prediction

        prediction = model.predict(scaled)[0]

        

        result = {

            "fault_detected": bool(prediction),

             "status": "Fault" if prediction == 1 else "Normal"
 }

        return jsonify(result)

    

    except Exception as e:

        return jsonify({"error": str(e)})



# Run Flask server

if __name__ == '__main__':

    app.run(host='0.0.0.0', port=8080)
