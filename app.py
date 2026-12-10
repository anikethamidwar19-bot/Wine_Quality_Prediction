from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load the trained classification model
model = joblib.load("wine_quantity_prediction.pkl")

# Independent variable names
columns = [
    'fixed acidity',
    'volatile acidity',
    'citric acid',
    'residual sugar',
    'chlorides',
    'free sulfur dioxide',
    'total sulfur dioxide',
    'density',
    'pH',
    'sulphates',
    'alcohol'
]

@app.route('/', methods=['GET', 'POST'])
def home():

    prediction = None

    if request.method == 'POST':

        # Get input values from HTML
        values = []

        for column in columns:
            value = float(request.form[column])
            values.append(value)

        # Convert input into DataFrame
        input_data = pd.DataFrame([values], columns=columns)

        # Predict wine quality
        result = model.predict(input_data)

        prediction = result[0]

    return render_template('index.html',
                           columns=columns,
                           prediction=prediction)


if __name__ == '__main__':
    app.run(debug=True)