import requests
import os
from dotenv import load_dotenv
from core.utils import sign_payload, get_timestamp

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
BASE_URL = os.getenv("BASE_URL")

class BinanceAPI:

    def __init__(self):
        self.headers = {"X-MBX-APIKEY": API_KEY}

    def send_request(self, method, endpoint, params=None):
        if params is None:
            params = {}

        params["timestamp"] = get_timestamp()
        params["signature"] = sign_payload(API_SECRET, params)

        url = BASE_URL + endpoint

        for attempt in range(3):  # retry logic
            try:
                if method == "POST":
                    res = requests.post(url, headers=self.headers, params=params)
                else:
                    res = requests.get(url, headers=self.headers, params=params)

                data = res.json()

                if res.status_code == 200:
                    return data
                else:
                    raise Exception(data)

            except Exception as e:
                if attempt == 2:
                    raise e