#Validating Users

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