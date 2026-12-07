import sys
import requests
from PyQt5.QtWidgets import (QApplication, QLabel, QLineEdit,
                             QPushButton, QWidget, QVBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
import os
os.system('cls' if os.name == 'nt' else 'clear')

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Weather app')
        self.setWindowIcon(QIcon('C:\\Users\\TUF\\Downloads\\weather-icon.png'))
        
        self.setGeometry(1250, 250, 400, 450)

        self.label = QLabel('Enter city name:', self)
        self.input = QLineEdit(self)
        self.button = QPushButton('Get Weather', self)
        self.temp = QLabel(self)
        self.emoji = QLabel(self)
        self.des = QLabel(self)

        self.initUI()

    def initUI(self):
        vbox = QVBoxLayout()

        vbox.addWidget(self.label)
        vbox.addWidget(self.input)
        vbox.addWidget(self.button)
        vbox.addWidget(self.temp)
        vbox.addWidget(self.emoji)
        vbox.addWidget(self.des)

        self.setLayout(vbox)

        self.label.setAlignment(Qt.AlignCenter)
        self.input.setAlignment(Qt.AlignCenter)
        self.temp.setAlignment(Qt.AlignCenter)
        self.emoji.setAlignment(Qt.AlignCenter)
        self.des.setAlignment(Qt.AlignCenter)

        self.label.setObjectName('label')
        self.input.setObjectName('input')
        self.button.setObjectName('button')
        self.temp.setObjectName('temp')
        self.emoji.setObjectName('emoji')
        self.des.setObjectName('des')
        
        self.setStyleSheet("""
            QWidget {
                background-color: #171923;
                color: #F5F5F5;
                font-family: 'Segoe UI';
            }

            QLabel#label {
                font-size: 32px;
                font-weight: bold;
                color: #F5F5F5;
                padding: 10px;
            }

            QLineEdit#input {
                background-color: #252B3A;
                color: #FFFFFF;
                border: 2px solid #3B4252;
                border-radius: 12px;
                padding: 10px;
                font-size: 24px;
                selection-background-color: #F59E0B;
            }

            QLineEdit#input:focus {
                border: 2px solid #F59E0B;
            }

            QPushButton#button {
                background-color: #F59E0B;
                color: #171923;
                border: none;
                border-radius: 12px;
                padding: 12px;
                font-size: 22px;
                font-weight: bold;
            }

            QPushButton#button:hover {
                background-color: #FBBF24;
            }

            QPushButton#button:pressed {
                background-color: #D97706;
            }

            QLabel#temp {
                font-size: 75px;
                font-weight: bold;
                color: #F59E0B;
                padding-top: 10px;
            }

            QLabel#emoji {
                font-size: 90px;
                font-family: 'Segoe UI Emoji';
                background-color: transparent;
                padding: 5px;
            }

            QLabel#des {
                font-size: 30px;
                color: #A0AEC0;
                padding-bottom: 15px;
            }""")

        self.button.clicked.connect(self.get_weather)
        self.input.returnPressed.connect(self.get_weather)

    def get_weather(self):
        api = '0d1037c2cbccdbaf384ea4c6e8790610'
        city = self.input.text().strip()
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api}'

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data['cod'] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.display_error("Not found:\nCity not found")
                case 500:
                    self.display_error("Internal server error:\nPlease try again later")
                case 502:
                    self.display_error("Bad gateway:\nInvalid response from the server")
                case 503:
                    self.display_error("Service unavailable:\nServer is down")
                case 504:
                    self.display_error("Gateway timeout:\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occurred:\n{http_error}")

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many Redirects:\nCheck the URL")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")

    def display_error(self, message):
        self.temp.setStyleSheet('font-size: 30px;')
        self.temp.setText(message)
        self.emoji.clear()
        self.des.clear()

    def display_weather(self, data):
        self.temp.setStyleSheet('font-size: 70px;')
        temp_k = data['main']['temp']
        temp_c = temp_k - 273.15
        weather_id = data['weather'][0]['id']
        weather_des = data['weather'][0]['description']

        self.temp.setText(f'{temp_c:.0f}°C')
        self.emoji.setText(self.weather_emoji(weather_id))
        self.des.setText(weather_des)

    def weather_emoji(self, weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""

def main():
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()