from requests import *
import json
import time

host = "http://192.168.1.202"
address = "/json/state"
global_debug = True

def change_led_state(state: bool, level: int = 255, debug: bool = global_debug):
    url = host + address
    payload = {
        "on": state,
        "bri": level
    }
    headers = {
        'Content-Type': 'application/json'
    }
    response = post(url, data=json.dumps(payload), headers=headers)
    if debug:
        print(f"Sent payload: {payload} to {url}")
        print(f"Response: {response.status_code} - {response.text}")
    return response.json()

while True:
    change_led_state(True, level=255)  # Turn LED on
    time.sleep(0.2)          # Wait for 0.2 seconds
    change_led_state(False, level=0) # Turn LED off
    time.sleep(0.2)          # Wait for 0.2 seconds