import requests, csv

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    data.append({
    "id": 11,
    "name": "Test User",
    "email": "invalid-email"
})


    with open("op.csv", "w", newline="") as opfile, open("err.csv", "w", newline="") as errfile:

        opfieldnames = ["id", "name", "email"]
        opwriter = csv.DictWriter(opfile, fieldnames=opfieldnames)
        opwriter.writeheader()
        errfieldnames = ["id", "name", "email"]
        errwriter = csv.DictWriter(errfile, fieldnames=errfieldnames)
        errwriter.writeheader()

        for user in data:
            try:
                Id = user["id"]
                if Id is None or Id <= 0:
                    raise ValueError("id must be positive")
                name = user["name"].strip()
                if not name:
                    raise ValueError("name cant be empty")
                email = user["email"].strip()
                if not email:
                    raise ValueError("email cant be empty")
                if '@' not in email:
                    raise ValueError("invalid email format")


            except (KeyError, ValueError) as e:
                print("Invalid data found: ", e)
                errwriter.writerow({
                	"name":user.get("name",""),
                	"email":user.get("email","")
                	})
            else:
                record = {"id": Id, "name": name, "email": email}
                opwriter.writerow(record)
except requests.exceptions.RequestException as e:
    print("API faield: ", e)
