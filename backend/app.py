from flask import Flask, render_template, jsonify
from connection import coll
import os

app = Flask(__name__)

PORT = int(os.environ.get('PORT', 4000))

@app.route('/')
def index():

    # env = dict(os.environ)

    # print(env)

    # return "Hello from Flask on Kubernetes 🚀"
    return jsonify({'Message':'Backend Is Running'})

@app.route('/api/get')
def api():

    names = coll.find({}, {'_id': 0})
    result = [n['value'] for n in names]

    # names = coll.find()

    # result = []

    for name in names:

        result.append(name['value'])

    result = {
        'data' : result
    }

    return jsonify(result)

@app.route('/api/add/<name>')
def add(name):

    coll.insert_one({'value' : name})

    return jsonify({'Message' : f'{name} Added'})

if __name__ == '__main__':

    app.run(debug=True, port=PORT, host='0.0.0.0')