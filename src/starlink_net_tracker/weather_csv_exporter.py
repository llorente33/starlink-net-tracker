import os
import csv
from datetime import datetime

timestamp = datetime.now().strftime("%Y%m%d")
filename = 'weather_metrics.csv'

BASE_DIR_PATH = os.path.abspath('.')
LOG_DIR_PATH = os.path.join(BASE_DIR_PATH, 'logs')
DATA_FILE_PATH = os.path.join(LOG_DIR_PATH, filename)


def store_weather_metrics(one_weather_object):
    # Does the file already exist? 
    # Cause if it does, don't write the column names again --> Simply populate rows
    file_exists = os.path.isfile(DATA_FILE_PATH)
    
    with open(DATA_FILE_PATH, 'a', encoding='utf-8') as weather_csv:
        weather_writer = csv.writer(weather_csv)

        if not file_exists:
            weather_writer.writerow([
                "latitude", 
                "longitude", 
                "timezone", 
                "datetime", 
                "temperature_c", 
                "humidity_pct", 
                "precipitation_mm", 
                "wind_speed_kmh"
            ])

        weather_writer.writerow([
            one_weather_object.latitude,
            one_weather_object.longitude, 
            one_weather_object.timezone,
            one_weather_object.datetime.isoformat(),
            one_weather_object.temperature_c,
            one_weather_object.humidity_pct,
            one_weather_object.precipitation_mm,
            one_weather_object.wind_speed_kmh
        ])