import pandas as pd
import random
import time
from datetime import datetime
#import os
from database_manager import save_weather

#FILE_NAME = "data/weather_data.xlsx"

print("Weather Simulator Started...")

while True:

    temperature = random.randint(24, 40)

    humidity = random.randint(35, 95)

    rain_probability = random.randint(0, 100)

    wind_speed = random.randint(1, 25)

    # Weather Condition
    if rain_probability >= 70:
        condition = "Rainy"
    elif humidity >= 80:
        condition = "Cloudy"
    elif temperature >= 36:
        condition = "Hot"
    else:
        condition = "Sunny"

    df = pd.DataFrame([{
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Rain Probability": rain_probability,
        "Wind Speed": wind_speed,
        "Weather Condition": condition
    }])

    save_weather(

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        temperature,

        humidity,

        rain_probability,

        wind_speed,

        condition

    )
    print(df)

    time.sleep(5)