from flask import Flask, render_template
import os
import requests

app = Flask(__name__)

PORT = int(os.environ.get('PORT', 9000))

BACKEND_URL = os.environ.get('BACKEND_URL', 'http://localhost:4000')

@app.route('/')
def index():
    #get from api

    response = requests.get(f'{BACKEND_URL}/api/get')

    data = response.json()

    print(data, type(data))

    env = dict(os.environ)

    # print(env)

    # return "Hello from Flask on Kubernetes 🚀"
    return render_template('index.html', env = env)

if __name__ == '__main__':

    app.run(debug=True, port=PORT, host='0.0.0.0')