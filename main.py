from flask import Flask

app = Flask(__name__)

# Корневой маршрут
@app.route('/')
def home():
    return "Hello, Flask!"

# Маршрут с именем пользователя
@app.route('/user/<name>')
def greet_user(name):
    return f"Hello, {name}!"

if __name__ == '__main__':
    app.run(debug=True)
