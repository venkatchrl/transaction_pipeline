import requests 
import time 

url = "https://jsonplaceholder.typicode.com/users"

for attempt in range(3):
	try:
		response = requests.get(url, timeout=10)
		if response.status_code >=500 :
			raise requests.exceptions.RequestException(f"server error: {response.status_code}")
		response.raise_for_status

		print("success")
		break 

	except requests.exceptions.RequestException as e:
		delay = 2**attempt
		print(f"Attempt {attempt+1} failed: ",e)
		print(f"waiting {delay} seconds... ")
		time.sleep(2)
