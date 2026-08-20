from src.api import fetch_users
from src.validation import validate_users
from src.output import save_users,save_errors
from src.transform import transform_user

#fetching users from API module
data = fetch_users()

#Validating each user based on requirments
valid_users = []
errors = []

for user in data:
	valid,error = validate_users(user)

	if valid:
		record = transform_user(user)
		valid_users.append(record)
	else:
		errors.append({
			"id":user.get("id",""),
			"name":user.get("name",""),
			"email":user.get("email",""),
			"error_reason":error

			})

save_users(valid_users)
save_errors(errors)