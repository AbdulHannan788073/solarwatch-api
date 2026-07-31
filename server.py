from flask import Flask, jsonify
from flask_cors import CORS
import requests
import os
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)  # Allows your Netlify site to talk to this server

# Your NASA API key is hidden here as an environment variable
NASA_API_KEY = os.environ.get('NASA_API_KEY', 'DEMO_KEY')
NASA_BASE = 'https://api.nasa.gov'

@app.route('/')
def home():
    return "SolarWatch API is running!"

@app.route('/api/apod')
def apod():
    """Astronomy Picture of the Day"""
    r = requests.get(f'{NASA_BASE}/planetary/apod?api_key={NASA_API_KEY}')
    return jsonify(r.json())

@app.route('/api/flares')
def flares():
    """Solar Flares - last 30 days"""
    end = datetime.now()
    start = end - timedelta(days=30)
    params = {
        'startDate': start.strftime('%Y-%m-%d'),
        'endDate': end.strftime('%Y-%m-%d'),
        'api_key': NASA_API_KEY
    }
    r = requests.get(f'{NASA_BASE}/DONKI/FLR', params=params)
    return jsonify(r.json())

@app.route('/api/storms')
def storms():
    """Geomagnetic Storms - last 30 days"""
    end = datetime.now()
    start = end - timedelta(days=30)
    params = {
        'startDate': start.strftime('%Y-%m-%d'),
        'endDate': end.strftime('%Y-%m-%d'),
        'api_key': NASA_API_KEY
    }
    r = requests.get(f'{NASA_BASE}/DONKI/GST', params=params)
    return jsonify(r.json())

@app.route('/api/cme')
def cme():
    """Coronal Mass Ejections - last 30 days"""
    end = datetime.now()
    start = end - timedelta(days=30)
    params = {
        'startDate': start.strftime('%Y-%m-%d'),
        'endDate': end.strftime('%Y-%m-%d'),
        'api_key': NASA_API_KEY
    }
    r = requests.get(f'{NASA_BASE}/DONKI/CME', params=params)
    return jsonify(r.json())

@app.route('/api/maxkp')
def maxkp():
    """Max Kp Index - last 7 days"""
    end = datetime.now()
    start = end - timedelta(days=7)
    params = {
        'startDate': start.strftime('%Y-%m-%d'),
        'endDate': end.strftime('%Y-%m-%d'),
        'api_key': NASA_API_KEY
    }
    r = requests.get(f'{NASA_BASE}/DONKI/GST', params=params)
    data = r.json()
    
    max_kp = 0
    if data and len(data) > 0:
        for storm in data:
            if 'allKpIndex' in storm:
                for k in storm['allKpIndex']:
                    if k.get('kpIndex', 0) > max_kp:
                        max_kp = k['kpIndex']
    
    return jsonify({'maxKp': max_kp})

if __name__ == '__main__':
    app.run(debug=True)