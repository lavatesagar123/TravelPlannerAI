import requests

def get_weather(city):
    # Placeholder: requires OpenWeatherMap API key.
    api_key = "YOUR_OPENWEATHERMAP_API_KEY"
    if api_key == "YOUR_OPENWEATHERMAP_API_KEY":
        return "Weather API placeholder — add your OpenWeatherMap API key in utils/api_utils.py"
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        r = requests.get(url, timeout=5).json()
        if r.get('main'):
            return f"{r['weather'][0]['description'].title()} ({r['main']['temp']}°C)"
        return "Weather data not available"
    except Exception as e:
        return f"Weather fetch error: {e}"
