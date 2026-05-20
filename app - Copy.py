from flask import Flask, render_template, request, jsonify
import pandas as pd
import json

app = Flask(__name__)

# Load data from the CSV file
data = pd.read_csv('/mnt/data/Data.csv')

# Extract symptoms from the first row, excluding the first and last column
symptoms = list(data.columns)[1:-1]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_symptoms', methods=['GET'])
def get_symptoms():
    return jsonify(symptoms)

@app.route('/check_symptoms', methods=['POST'])
def check_symptoms():
    # Get symptoms from the request body
    symptoms_selected = request.json.get('symptom1'), request.json.get('symptom2'), request.json.get('symptom3')

    # Filter the data for rows where selected symptoms are present
    filtered_data = data.copy()
    for symptom in symptoms_selected:
        filtered_data = filtered_data[filtered_data[symptom] == 1]

    # Sort by the 'frequency' column and get the top 5 results
    filtered_data = filtered_data.sort_values(by='frequency', ascending=False)
    top_diseases = filtered_data.head(5)[['disease', 'frequency']].to_dict(orient='records')

    return jsonify(top_diseases)

if __name__ == '__main__':
    app.run(debug=True)
