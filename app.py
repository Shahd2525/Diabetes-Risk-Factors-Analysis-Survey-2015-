from flask import Flask, request, render_template
import joblib
import pandas as pd

app = Flask(__name__)
model = joblib.load('svm_diabets_model.pkl')

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Predict route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        features = [float(request.form.get(f)) for f in ['HighBP', 'BMI', 'GenHlth', 'MentHlth', 'PhysHlth', 'Age']]
        input_data = pd.DataFrame([features], columns=['HighBP', 'BMI', 'GenHlth', 'MentHlth', 'PhysHlth', 'Age'])
        prediction = model.predict(input_data)[0]
        return render_template('index.html', prediction=f'Diabetes Prediction: {"Yes" if prediction == 1 else "No"}')
    except Exception as e:
        return render_template('index.html', prediction=f"Error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)

