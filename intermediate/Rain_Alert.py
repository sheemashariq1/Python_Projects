import requests
from twilio.rest import Client

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = "YOUR OWN API KEY"
account_sid = "YOUR TWILIO ACCOUNT ID"
auth_token = "YOUR TWILIO AUTH TOKEN"

weather_params = {
    "lat": 46.947975,
    "lon": 7.447447,
    "appid": api_key,
    "cnt": 4,
}

response = requests.get(OWM_Endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
     from_="whatsapp:TWILIO_WHATSAPP_NUMBER",
     body="It's going to rain today. Remember to bring an umbrella",
     to="whatsapp:YOUR_TWILIO_VERIFIED_NUMBER")
    
    print(message.status)