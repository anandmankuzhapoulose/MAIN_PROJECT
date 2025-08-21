# Import the python file containing the ML model
from flask import Flask, request, render_template,jsonify # Import flask libraries
import pandas as pd # Pandas library for dealing with tabular datasest
import numpy as np  # Numpy library for Numerical operations
import json # to deal with JSON data format
import pickle
import os
from werkzeug.utils import secure_filename
import shap








# Initialize the flask class and specify the templates directory
app = Flask(__name__, template_folder='templates')
 
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)



# Load the trained model
filename = "XGB_model.pickle"
with open(filename, "rb") as file:
    xgb_model = pickle.load(file)






# Default route set as 'home'
@app.route('/')
def opening():
    return render_template('opening.html') # Render home.html




@app.route('/signup',methods=['POST'])
def signup():
	if request.method == 'POST':
		return render_template('signup.html') # Render home.html

@app.route('/signupsuccess',methods=['POST'])
def signupsuccess():
	if request.method == 'POST':
		credentials = [(x) for x in request.form.values()]
		print(credentials)
		username = credentials[0]
		password = credentials[1]
		print(type(username))

		file = open("Username/username.txt", "w")
		a = file.write(username)
		file.close()

		file = open("Password/password.txt", "w")
		a = file.write(password)
		file.close()
		return render_template('signupsuccess.html')



@app.route('/login',methods=['POST'])
def login():
    if request.method == 'POST':
    	return render_template('login.html') # Render home.html





# Default route set as 'home'
@app.route('/landing',methods=['POST'])
def landing():
	if request.method == 'POST':
		lcredentials = [(x) for x in request.form.values()]
		print(lcredentials)
		lusername = lcredentials[0]
		lpassword = lcredentials[1]
		print(type(lusername))

		f = open("Username/username.txt", "r")
		username = f.read()
		f = open("Password/password.txt", "r")
		password = f.read()
		print(lusername, username, lpassword, password)

		if username==lusername and password==lpassword:
			print('match')
			template = 'landing.html'
		elif username!=lusername or password!=lpassword:
			print('No')
			template = 'loginfailed.html'

		return render_template(template)


# Default route set as 'home'
@app.route('/home',methods=['POST'])
def home():
	if request.method == 'POST':
		return render_template('home.html')

# Default route set as 'home'
@app.route('/landing2',methods=['POST'])
def landing2():
	if request.method == 'POST':
		return render_template('landing.html')






@app.route('/result', methods=['POST'])
def result():
    if 'file' not in request.files:
        return "No file uploaded", 400

    file = request.files['file']
    if file.filename == '':
        return "No file selected", 400
    base_insurance = request.form.get('base_premium')


    try:
        df = pd.read_csv(file)
        print("CSV Shape:", df.shape)  # Print shape in terminal
        y_pred = xgb_model.predict(df)

        labels = {0: "Normal", 1: "MiTM", 2: "Replay", 3: "DDoS"}
        pred_class = y_pred[0]


        type = labels[pred_class]
        if pred_class == 0:
        	result = 'No Attack found'
        else:
        	result = 'Attack found'

        print("Prediction:", result)

        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(df)
        print(shap_values)

        

        

        return render_template("result.html", result = result, type = type)
   
    except Exception as e:
        return f"Error processing file: {e}", 500


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/research')
def research():
    return render_template('research.html')

# Run the Flask server
if(__name__=='__main__'):
    app.run(debug=True)        