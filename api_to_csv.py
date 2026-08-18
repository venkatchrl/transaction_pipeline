import requests, csv

url = "https://jsonplaceholder.typicode.com/users"

try:
	response = requests.get(url, timeout=10)
	response.raise_for_status()
	data = response.json()

	with open("users.csv","w",newline="") as output_file,\
	open("errors.csv","w",newline="") as error_file:

		output_fieldnames = ["name","email"]
		output_writer = csv.DictWriter(output_file,fieldnames=output_fieldnames)
		output_writer.writeheader()

		error_fieldnames = ["name","email"]
		error_writer = csv.DictWriter(error_file,fieldnames=error_fieldnames)
		error_writer.writeheader()

		for user in data:
			try:
				name = user['name']
				email = (user['email']).strip()
				if not email:
					raise ValueError("email cannot be empty")

			except (KeyError,ValueError):
				error_writer.writerow({
					"name":user.get("name",""),
					"email":user.get("email","")
					})

			else:
				record = {
				"name":name,
				"email":email
				}
				output_writer.writerow(record)


except requests.exceptions.RequestException as e:
	print("API Request Failed: ",e)
