import requests

url = "https://jsonplaceholder.typicode.com/users"

try:
	response = requests.get(url)
	response.raise_for_status()
	data = response.json()

	for user in data:
		name = user["name"]
		email = user["email"]
		print(name,email)

except requests.exceptions.RequestException as e:
	print("API request failed: ",e) 