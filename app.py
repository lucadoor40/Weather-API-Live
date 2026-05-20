from flask import Flask
import requests

app = Flask(__name__)

API_KEY = 'caaa35a3a9b7fef8065f3ffdd4f59504'


class Weather:
    def __init__(self, city):
        self.city = city


@app.route('/<city>', methods=['GET', 'POST'])
def condition(city):
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=pt_br'
    resposta = requests.get(url)
    dados = resposta.json()

    if dados.get('main'):
        temperature = dados['main']['temp']
        humidity = dados['main']['humidity']

    if temperature > 60:
        clima = "It´s impossible to survive in this temperature"
    elif temperature >= 50 and temperature < 60:
        clima = "It´s almost impossible to survive in this temperature"
    elif temperature < 50 and temperature >= 40:
        clima = "It's extremely hot"
    elif temperature < 40 and temperature >= 30:
        clima = "It's very hot"
    elif temperature < 30 and temperature >= 24:
        clima = "It´s hot"
    elif temperature < 24 and temperature >= 18:
        clima = "It's a comfortable temperature"
    elif temperature < 18 and temperature >= 10:
        clima = "It's sligth cold"
    elif temperature < 10 and temperature >= 0:
        clima = "It's cold"
    elif temperature < 0 and temperature >= -10:
        clima = "It's very cold"
    elif temperature < -10 and temperature >= -30:
        clima = "It's extremely cold"
    elif temperature < -30 and temperature >= -50:
        clima = "It´s almost impossible to survive in this temperature"
    elif temperature < -50:
        clima = "It´s impossible to survive in this temperature"
    else:
        return "City not found"

    return f'''
    <meta http-equiv="refresh" content="10">

    Temperature in {city}: {temperature}°C<br>
    Humidity in {city}: {humidity}%<br>
    Condition: {clima}
    '''


if __name__ == '__main__':
    app.run(debug=True)