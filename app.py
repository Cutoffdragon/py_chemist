import pandas as pd
import numpy as np
import seaborn as sns
from flask import Flask, render_template, request
# from flask_sqlalchemy import SQLAlchemy # Will uncomment for later db integration

app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///py_chemist.db' # Will uncomment for later db integration
# db = SQLAlchemy(app) # Will uncomment for later db integration

@app.route('/')
def home():
    return render_template('index.html')

# Upload route for CSV
@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return "No file part in request", 400
    
    file = request.files['file']
    if file.filename == '':
        return "No file selected", 400
    
    if file and file.filename.endswith('.csv'):
        df = pd.read_csv(file)

        # Check to see if numeric columns exist
        if not any(df.dtypes.apply(lambda t: np.issubdtype(t, np.number))):
            return "No numeric columns found. Please upload a numeric dataset.", 400

        # Grab numeric columns only
        numeric_df = df.select_dtypes(include='number')

        # Return the first few rows to confirm successful upload
        return numeric_df.head().to_html()
    else:
        return "Invalid file type. Please upload a CSV.", 400

if __name__ == '__main__':
    app.run(debug=True)