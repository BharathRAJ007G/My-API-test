import requests
import json
from pprint import pprint

#  Mist Base URL
mist_base_url = "https://api.gc4.mist.com/api/v1/"
#Mist API header including Token
mist_token = "Ro9oavy1qkRojUP7Whe08Nh5RZAXaveWWtdnpw2Y6gciedPpdg54Dd0fIlfDKOg20B7Kfs9kF8vZh5Mz1kcGYT8eluvA5c4A"
mist_headers = {
    "Content-type": "application/json",
    "Authorization": f"Token {mist_token}"
}

# POST 'https://api.mist.com/api/v1/sites/<YOUR_SITE_ID>/wlans
mist_site_id ="5d1ab717-f1c3-49c6-aa3f-4ac1e213472b"
api_url = f"{mist_base_url}sites/{mist_site_id}/wlans"


# Creating the new Configurations
new_wlan = {}
new_wlan["ssid"]= "WLAN Bharath_ssid"
new_wlan['enable'] = True
new_wlan['auth'] = {"type": "psk", "psk": "Ilovewifi"}
new_wlan['band'] = "5"

mist_response = requests.post(api_url, data=json.dumps(new_wlan),headers = mist_headers)

if mist_response.status_code == 200:
    print(json.loads(mist_response.text))
else:
    print(f"Something went wrong.status code = {mist_response.status_code}")