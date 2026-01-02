from flask import Flask, render_template
import os

app = Flask(__name__)

PORT = int(os.environ.get('PORT', 8000))

@app.route('/')
def index():

    env = dict(os.environ)

    # print(env)

    # return "Hello from Flask on Kubernetes 🚀"
    return render_template('index.html', env = env)

if __name__ == '__main__':

    app.run(debug=True, port=PORT, host='0.0.0.0')