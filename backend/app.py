import os
import json
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import requests
from utils.ai_client import generate_outfit

load_dotenv()

app = Flask(__name__)
CORS(app)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
USER_DATA_FILE = os.path.join(DATA_DIR, 'user_data.json')
WARDROBE_FILE = os.path.join(DATA_DIR, 'wardrobe.json')

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

# Helper functions for data
def load_json(filepath, default_data):
    if not os.path.exists(filepath):
        with open(filepath, 'w') as f:
            json.dump(default_data, f, indent=4)
        return default_data
    with open(filepath, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return default_data

def save_json(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

# Initialize data
load_json(USER_DATA_FILE, {"name": "Guest", "location": {"latitude": 40.7128, "longitude": -74.0060, "city": "New York"}})
load_json(WARDROBE_FILE, {
    "items": [
        {"id": "1", "type": "shirt", "color": "white", "weather_suitability": ["hot", "warm"], "brand": "Generic", "category": "tops"},
        {"id": "2", "type": "pants", "color": "blue", "weather_suitability": ["warm", "cool"], "brand": "Generic", "category": "bottoms"},
        {"id": "3", "type": "jacket", "color": "black", "weather_suitability": ["cool", "cold"], "brand": "Generic", "category": "outerwear"}
    ]
})

@app.route('/api/user', methods=['GET'])
def get_user():
    return jsonify(load_json(USER_DATA_FILE, {}))

@app.route('/api/user', methods=['POST'])
def update_user():
    data = request.json
    user_data = load_json(USER_DATA_FILE, {})
    user_data.update(data)
    save_json(USER_DATA_FILE, user_data)
    return jsonify(user_data)

@app.route('/api/wardrobe', methods=['GET'])
def get_wardrobe():
    return jsonify(load_json(WARDROBE_FILE, {"items": []}))

@app.route('/api/wardrobe', methods=['POST'])
def add_wardrobe_item():
    data = request.json
    if not all(k in data for k in ("type", "color", "weather_suitability", "category")):
        return jsonify({"error": "Missing required fields"}), 400
    
    wardrobe = load_json(WARDROBE_FILE, {"items": []})
    
    # Generate simple ID
    new_id = str(len(wardrobe["items"]) + 1)
    new_item = {
        "id": new_id,
        "type": data["type"],
        "color": data["color"],
        "weather_suitability": data["weather_suitability"], # list of keywords like hot, cold, warm
        "brand": data.get("brand", "Unknown"),
        "category": data["category"]
    }
    wardrobe["items"].append(new_item)
    save_json(WARDROBE_FILE, wardrobe)
    return jsonify(new_item), 201

# Weather API Integration
@app.route('/api/weather', methods=['GET'])
def get_weather():
    lat = request.args.get('lat', 40.7128)
    lon = request.args.get('lon', -74.0060)
    
    try:
        # Open-Meteo free API
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        response = requests.get(url)
        response.raise_for_status()
        weather_data = response.json()
        
        current = weather_data.get('current_weather', {})
        temp = current.get('temperature', 20)
        
        # Determine weather condition keyword
        if temp < 10:
            condition = "cold"
        elif temp < 20:
            condition = "cool"
        elif temp < 28:
            condition = "warm"
        else:
            condition = "hot"
            
        return jsonify({
            "temperature": temp,
            "condition": condition,
            "is_day": current.get("is_day", 1)
        })
    except Exception as e:
        print(f"Weather API Error: {e}")
        return jsonify({
            "temperature": 20,
            "condition": "warm",
            "is_day": 1,
            "error": "Failed to fetch weather, using fallback."
        })

@app.route('/api/outfit/suggest', methods=['POST'])
def suggest_outfit():
    data = request.json
    weather_info = data.get('weather')
    if not weather_info:
        return jsonify({"error": "Weather info required"}), 400
        
    wardrobe = load_json(WARDROBE_FILE, {"items": []})
    outfit = generate_outfit(wardrobe, weather_info)
    return jsonify(outfit)

@app.route('/api/outfit/swap', methods=['POST'])
def swap_outfit():
    data = request.json
    weather_info = data.get('weather')
    current_outfit = data.get('current_outfit')
    
    if not weather_info or not current_outfit:
        return jsonify({"error": "Weather info and current_outfit required"}), 400
        
    wardrobe = load_json(WARDROBE_FILE, {"items": []})
    outfit = generate_outfit(wardrobe, weather_info, current_outfit, is_swap=True)
    return jsonify(outfit)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, port=port)
