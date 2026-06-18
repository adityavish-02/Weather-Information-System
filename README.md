# 🌤️ Weather Information System

A modular command-line Weather Information System built using **Python** and the **OpenWeatherMap REST API**. The application fetches real-time weather information for any city and displays it in a clean, user-friendly format.

---

## 📌 Features

* 🔍 Search weather by city name
* 🌡️ Current temperature (°C)
* 🤗 Feels-like temperature
* 💧 Humidity
* 🌬️ Wind Speed
* 🌪️ Atmospheric Pressure
* ☁️ Weather Description
* ❌ Handles invalid city names gracefully
* 🌐 Fetches live weather data using REST API
* 🧩 Modular project structure
* ⚠️ Exception handling for API and network errors

---

## 🛠️ Technologies Used

* Python 3
* Requests Library
* REST API
* JSON
* Git & GitHub

---

## 📂 Project Structure

```
Weather-Information-System/
│
├── main.py                 # User Interface
├── weather.py              # API communication and data processing
├── config.py               # API Key (ignored by Git)
├── config_example.py       # Sample configuration
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 How It Works

1. The user enters a city name.
2. The application sends an HTTP GET request to the OpenWeatherMap API.
3. The API returns weather data in JSON format.
4. The required information is extracted from the JSON response.
5. The formatted weather details are displayed to the user.

---

## 📷 Sample Output

```
=================================
   Weather Information System
=================================

1. Search Weather
2. Exit

Enter your choice: 1

Enter city name: Agartala

--------------------------------
City         : Agartala
Temperature  : 29.8°C
Feels Like   : 33.1°C
Humidity     : 82%
Pressure     : 1004 hPa
Wind Speed   : 2.8 m/s
Description  : overcast clouds
--------------------------------
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Weather-Information-System.git
```

Move into the project directory:

```bash
cd Weather-Information-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `config.py` file:

```python
API_KEY = "YOUR_API_KEY"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
```

Run the project:

```bash
python main.py
```

---

## 📖 Concepts Practiced

* Object-Oriented Programming
* Modular Programming
* Functions
* Exception Handling
* REST APIs
* HTTP GET Requests
* Query Parameters
* JSON Parsing
* Python Dictionaries
* Python Modules
* Error Handling
* Git & GitHub

---

## 🎯 Future Improvements

* 5-Day Weather Forecast
* Weather History
* Search Multiple Cities
* Save Search History
* Colored Console Output
* Graphical User Interface (Tkinter/PyQt)
* Weather Icons
* Unit Conversion (°C / °F)

---

## 👨‍💻 Author

**Aditya Kumar Vishwakarma**

B.Tech, Electronics and Communication Engineering
National Institute of Technology Agartala

GitHub: https://github.com/adityavish-02