import requests
import time
import logging

#logging  messages to log file
# logging.basicConfig(level = logging.INFO,
#                     format = "%(asctime)s - %(levelname)s - %(message)s",
#                     filename = "pipeline.log")

#Extracting data from API
def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            logging.info("fetching data")
            return data

        except requests.exceptions.RequestException as e:
            logging.warning(f"Attempt {attempt+1} failed, {e}")

            if attempt < 2:
                delay = 2**attempt
                logging.warning(f"Waiting to retry in {delay} seconds ")
                time.sleep(delay)
            else:
                logging.error("Failed to fetch API")
