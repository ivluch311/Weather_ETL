import requests
import logging
from airflow.models import Variable

api_key = Variable.get("WEATHER_API_KEY")
api_url = f'http://api.weatherstack.com/current?access_key={api_key}&query=Krasnodar'

def fetch_data():
    logging.info('Fetching data...')
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        logging.info('OK')
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.info(f"Error: {e}")
        raise 


# def fake_fetch():
#     return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-08-09 11:15', 'localtime_epoch': 1754738100, 'utc_offset': '-4.0'}, 'current': {'observation_time': '03:15 PM', 'temperature': 25, 'weather_code': 116, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0002_sunny_intervals.png'], 'weather_descriptions': ['Partly cloudy'], 'astro': {'sunrise': '06:01 AM', 'sunset': '08:02 PM', 'moonrise': '08:30 PM', 'moonset': '06:04 AM', 'moon_phase': 'Full Moon', 'moon_illumination': 100}, 'air_quality': {'co': '345.95', 'no2': '21.645', 'o3': '137', 'so2': '11.84', 'pm2_5': '18.685', 'pm10': '19.425', 'us-epa-index': '2', 'gb-defra-index': '2'}, 'wind_speed': 6, 'wind_degree': 105, 'wind_dir': 'ESE', 'pressure': 1025, 'precip': 0, 'humidity': 43, 'cloudcover': 50, 'feelslike': 26, 'uv_index': 6, 'visibility': 16, 'is_day': 'yes'}}