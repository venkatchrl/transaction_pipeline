import csv

def save_users(users):

	with open("users.csv","w",newline="") as output_file:

		output_fieldnames = ["id","name","email"]
		outputwriter = csv.DictWriter(output_file, fieldnames=output_fieldnames)
		outputwriter.writeheader()

		for user in users:
			outputwriter.writerow(user)


def save_errors(errors):

	with open("errors.csv","w",newline="") as error_file:

		error_fieldnames = ["id","name","email","error_reason"]
		errorwriter = csv.DictWriter(error_file, fieldnames=error_fieldnames)
		errorwriter.writeheader()

		for error in errors:
			errorwriter.writerow(error)
