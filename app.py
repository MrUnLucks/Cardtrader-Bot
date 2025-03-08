# filepath: /d:/Repos/CardtraderBot/app.py
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
from pathlib import Path
import requests

# instantiate the app
app = Flask(__name__, static_folder='output')
app.config.from_object(__name__)

# enable CORS
CORS(app, resources={r'/*': {'origins': '*'}})

# sanity check route
@app.route('/ping', methods=['GET'])
def ping_pong():
    return jsonify('pong!')

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/submitCard', methods=['POST'])
def asd():
    data = request.get_json()
    return jsonify(data)

if __name__ == '__main__':
    app.run()