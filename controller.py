
# A simple controller for a heater that uses a temperature sensor to determine when to turn the heater on or off.

import FakeRPi.GPIO as GPIO
import time
import requests

import board
import adafruit_ahtx0

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
PULL_SECONDS = 5
HTTP_TIMEOUT = 5
TARGET_TEMPERATURE = 24

GPIO_PIN = 26

sensor = adafruit_ahtx0.AHTx0(board.I2C())

WEATHER_PARAMS = {
    "latitude": 34.4140,
    "longitude": -119.8489,
    "hourly": "temperature_2m",
}

def fetch_weather() -> dict: 
    '''
    Fetch the weather data from the Open-Meteo API. Returns a dictionary containing hourly temperature data for the specified location.
    
    :return: Description
    :rtype: dict
    '''

    r = requests.get(WEATHER_URL, params=WEATHER_PARAMS, timeout=HTTP_TIMEOUT)
    print(r.url)
    r.raise_for_status()
    data=r.json()
    return data

def heater_setup():
    '''
    Configure the GPIO pin for controlling the heater. Sets the specified GPIO pin as an output and initializes it to LOW (heater off).
    '''

    GPIO.setmode(GPIO.BCM)
    GPIO.setup(GPIO_PIN, GPIO.OUT, initial=GPIO.LOW)

def fetch_temperature_from_sensor() -> float: 
    '''
    Fetch the temperature from the temperature sensor.
    
    :return: The current temperature reading from the sensor.
    :rtype: float
    '''

    temperature = sensor.temperature
    return temperature

def heat_on():
    '''
    Turn the heater on
    '''
    GPIO.output(GPIO_PIN, GPIO.HIGH)

def heat_off():
    '''`
    Turn the heater off
    '''
    GPIO.output(GPIO_PIN, GPIO.LOW)

def main():
    heater_setup()
    while True:
        current_temperature = fetch_temperature_from_sensor()
        if (current_temperature > TARGET_TEMPERATURE):
            heat_on()
        else:
            heat_off()

        time.sleep(PULL_SECONDS)
        
if __name__ == "__main__":
    main()







