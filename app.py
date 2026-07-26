import os
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """Página principal com Cesium viewer"""
    return render_template('index.html')

@app.route('/api/captures', methods=['GET'])
def get_captures():
    """Lista de LiDAR captures (dummy data)"""
    captures = [
        {
            "id": "dummy_001",
            "name": "Dummy LiDAR Capture",
            "location": "Lisboa, Parque da Cidade",
            "date": "2026-07-26T14:00:00Z",
            "coordinates": {
                "lat": 38.7223,
                "lon": -9.1393,
                "alt": 78.5
            },
            "device": "iPhone 12 Pro",
            "ply_url": "/data/dummy.ply",
            "point_count": 100000
        }
    ]
    return jsonify(captures)

@app.route('/api/360-videos', methods=['GET'])
def get_360_videos():
    """Lista de videos 360 (dummy data)"""
    videos = [
        {
            "id": "mock_360_001",
            "name": "Mock 360 Video",
            "location": "Lisboa",
            "url": "/static/assets/mock360.mp4",
            "thumbnail": "/static/assets/mock360_thumb.jpg"
        }
    ]
    return jsonify(videos)

@app.route('/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({"status": "ok", "version": "0.1.0"})

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
