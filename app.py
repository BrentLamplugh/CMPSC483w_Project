from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():  # put application's code here
    return 'Hello World!'

# Test comment to see if this really worked

if __name__ == '__main__':
    app.run()
