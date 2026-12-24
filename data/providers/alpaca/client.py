import requests

class AlpacaClient:
    BASE_URL = "https://data.alpaca.markets/v2/"

    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
        "APCA-API-KEY-ID": self.api_key,
        "APCA-API-SECRET-KEY": self.api_secret
    })


    def get_historical_bars(self, symbol: str, start: str, end: str, timeframe: str = "1D"):
        url = f"{self.BASE_URL}stocks/{symbol}/bars"
        params = {
            "start": start,
            "end": end,
            "timeframe": timeframe
        }
        response = self.session.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Error fetching historical bars: {response.status_code} - {response.text}")