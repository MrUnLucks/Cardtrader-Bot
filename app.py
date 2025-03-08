# filepath: /d:/Repos/CardtraderBot/app.py
from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
from pathlib import Path

# instantiate the app
app = Flask(__name__, static_folder='output2')
app.config.from_object(__name__)

# enable CORS
CORS(app, resources={r'/*': {'origins': '*'}})

# sanity check route
@app.route('/ping', methods=['GET'])
def ping_pong():
    return jsonify('pong!')

@app.route('/asd')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_file(path):
    return send_from_directory(app.static_folder, path)

if __name__ == '__main__':
    app.run()