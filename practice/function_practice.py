import requests,time
def fetch_users():
	url = "https://jsonplaceholder.typicode.com/users"
	for attempt in range(3):
		try:	
			response = requests.get(url,timeout=10)
			response.raise_for_status()
			data = response.json()
			print("fetching data")
			return data

		except requests.exceptions.RequestException as e:
			print(f"Attempt {attempt+1} failed, ",e)

			if attempt<2:
				delay = 2**attempt
				print(f"waiting {delay} seconds...")
				time.sleep(delay)



	
def validate_users(user):


	if user["id"]<=0:
		return False, "id must be positive"
	if not user["name"]:
		return False, "name cannot be empty"
	if not user["email"]:
		return False, "email cannot be empty"	
	if '@' not in user["email"]:
		return False, "invalid email format"

	return True,None

data = fetch_users()


for user in data:
	valid, error = validate_users(user)

	if valid:
		print("Valid: ", user["name"])
	if not valid:
		print("InValid: ",error)