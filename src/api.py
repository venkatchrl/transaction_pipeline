import requests
import time 

#Extracting data from API
def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            print("fetching data")
            return data

        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt+1} failed, ", e)

            if attempt < 2:
                delay = 2**attempt
                print(f"waiting {delay} seconds...")
                time.sleep(delay)
