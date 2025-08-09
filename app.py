from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Welcome to the Sample Python Website!</h1><p>This is a simple Flask app.</p>'

if __name__ == '__main__':
    app.run(debug=True)
