from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# मॉडल को लोड करें (पक्का करें कि 'bike_model.pkl' उसी फोल्डर में हो)
try:
    with open('bike_model.pkl', 'rb') as f:
        model = pickle.load(f)
except FileNotFoundError:
    print("Error: 'bike_model.pkl' फाइल नहीं मिली! पहले नोटबुक में मॉडल सेव करें।")

@app.route('/')
def home():
    # यह 'templates' फोल्डर के अंदर 'index.html' को ढूंढेगा
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            # HTML फॉर्म से डेटा लेना
            kms_driven = float(request.form['kms_driven'])
            age = float(request.form['age'])
            power = float(request.form['power'])

            # मॉडल के लिए इनपुट तैयार करना (3 फीचर्स: kms, age, power)
            input_features = np.array([[kms_driven, age, power]])

            # प्रेडिक्शन करना
            prediction = model.predict(input_features)[0]

            # रिजल्ट को वापस पेज पर भेजना
            return render_template('index.html', 
                                   prediction_text=f'बाइक की अनुमानित कीमत ₹{round(float(prediction), 2)} है।')
        
        except Exception as e:
            return render_template('index.html', prediction_text=f"Error: {e}")

if __name__ == "__main__":
    app.run(debug=True)