import requests
import logging
import time

class AlpacaClient:
    BASE_URL = "https://data.alpaca.markets/v2/"
    TIMEOUT = 10  # seconds
    RETRYABLE_STATUS_CODES = [429,500, 502, 503, 504]
    NON_RETRYABLE_STATUS_CODES = [400, 401, 403]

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

        for i in range(3):  # Retry up to 3 times
            try:
                response = self.session.get(url, params=params, timeout=self.TIMEOUT)
                response.raise_for_status()
                return response.json()
            
            except requests.exceptions.Timeout:
                logging.warning(f"Attempt {i+1}: Request timed out while fetching historical bars.")

                if i < 2:  # Only wait if we are going to retry
                    time.sleep(2)  # Wait for 2 seconds before retrying
                else:
                    logging.error("Max retries reached. Failed to fetch historical bars.")
                    return None  # Max retries reached, return None
            
            except requests.exceptions.HTTPError as e:

                if response.status_code in self.RETRYABLE_STATUS_CODES:
                    logging.warning(f"Attempt {i+1}: Retryable HTTP error occurred: {e}. Retrying...")

                    if i < 2:  # Only wait if we are going to retry
                        if response.status_code == 429:
                            time.sleep(60)  # Wait for a minute before retrying
                        elif response.status_code in [500, 502, 503, 504]:
                            time.sleep(3)  # Wait for 3 seconds before retrying
                    else:
                        logging.error("Max retries reached. Failed to fetch historical bars.")
                        return None  # Max retries reached, return None
                elif response.status_code in self.NON_RETRYABLE_STATUS_CODES:
                    logging.error(f"Non-retryable HTTP error occurred: {e}")
                    return None
                else:
                    logging.error(f"Attempt {i+1}: Unexpected error occurred: {e}")
                    return None  # Unexpected error, return None
            
            except requests.exceptions.RequestException as e:
                logging.warning(f"Attempt {i+1}: Error fetching historical bars: {e}")
                if i < 2:  # Only wait if we are going to retry
                    time.sleep(2)  # Wait for 2 seconds before retrying
                else:
                    logging.error("Max retries reached. Failed to fetch historical bars.")
                    return None  # Max retries reached, return None