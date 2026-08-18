import json

with open("transactions.json","r") as source_file:
	data = json.load(source_file)

result={}
for row in data:
	# customer = row["customer"]
	amount = row["amount"]
	country = row["country"]

	if country=='India':
		result[country]=result.get(country,0)+amount

print(result)