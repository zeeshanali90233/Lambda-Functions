import json
import requests

def lambda_handler(event, context):
    body = json.loads(event.get("body", "{}"))
    city = body.get("city", "Lahore")

    cityRes=requests.get(f"https://p2pclouds.up.railway.app/v1/learn/weather?city={city}")

    weather_data = cityRes.json()
    return {
        "statusCode": 200,
        "body": json.dumps(weather_data)
    }
