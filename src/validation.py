import logging

# logging.basicConfig(level = logging.INFO,
#                     format = "%(asctime)s - %(levelname)s - %(message)s",
#                     filename = "pipeline.log")


#Validating Users

def validate_users(user):

	if user["id"]<=0:
		message = "id must be positive"
		logging.warning(f"User validation failed, {message}")
		return False, message

	if not user["name"]:
		message = "name cannot be empty"
		logging.warning(f"User validation failed, {message}")
		return False, message

	if not user["email"]:
		message = "email cannot be empty"
		logging.warning(f"User validation failed, {message}")
		return False, message	

	if '@' not in user["email"]:
		message = "Invalid email format"
		logging.warning(f"User validation failed, {message}")
		return False, message

	return True,None
