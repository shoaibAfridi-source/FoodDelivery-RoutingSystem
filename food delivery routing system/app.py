from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DB_FILE = 'peshawar_orders.json'

def init_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, 'w') as f:
            json.dump([], f)

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/apply.html')
def apply_page():
    return render_template('apply.html')

@app.route('/routing.html')
def routing_page():
    return render_template('routing.html')

# API for Orders
@app.route('/api/order', methods=['POST'])
def save_order():
    try:
        data = request.json
        if not data:
            return jsonify({"status": "error"}), 400
        
        # Peshawar metadata with Rider Ali
        data['city'] = "Peshawar"
        data['rider_assigned'] = "Ali"
        data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(DB_FILE, 'r+') as f:
            orders = json.load(f)
            orders.append(data)
            f.seek(0)
            json.dump(orders, f, indent=4)
            f.truncate()
            
        print(f"📦 Peshawar Order: {data.get('dish')} | Assigned to Rider: Ali")
        return jsonify({"status": "success", "rider": "Ali"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/get_latest_order', methods=['GET'])
def get_latest():
    try:
        if not os.path.exists(DB_FILE):
            return jsonify({"status": "empty"})
        with open(DB_FILE, 'r') as f:
            orders = json.load(f)
            if orders:
                latest = orders[-1]
                latest['rider_name'] = "Ali"
                return jsonify(latest)
            return jsonify({"status": "empty"})
    except:
        return jsonify({"status": "error"})

if __name__ == '__main__':
    init_db()
    print("------------------------------------------")
    print("🚀 PESHAWAR DELIVERY SYSTEM: ONLINE")
    print("📍 Zone: Peshawar City | Rider: Ali")
    print("------------------------------------------")
    app.run(debug=True, port=5000)