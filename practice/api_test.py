import requests

url = "https://jsonplaceholder.typicode.com/users"
params = {
	"id":1
}

try:
	response = requests.get(url,params=params,timeout=10)
	response.raise_for_status()
	print(response.url)
	print(response.status_code)
	
	data = response.json()

	for user in data:
		name = user["name"]
		email = user["email"]
		print(name,email)

except requests.exceptions.RequestException as e:
	print("API request failed: ",e) 