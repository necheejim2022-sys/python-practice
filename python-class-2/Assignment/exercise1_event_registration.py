      #Exercise1
#Event Registration System
full_name = input("Enter your full name: ")
email = input("Enter your email address: ")
age = input("Enter your age: ")
cityOfResidence = input("Enter your city of residence: ")

full_name = full_name.strip().title().upper()
email = email.strip().lower()
cityOfResidence = cityOfResidence.strip().title()
fullName_length = len(full_name)

#OutPut
print("--- Registration Summary ---")
print("Full Name: " ,full_name)
print("Email Address:" ,email)
print("Age:" , age)
print("City of Residence:" , cityOfResidence)
print("Number of characters in full name:" , fullName_length)
print("-------------------------------\nRegistration Completed Successfully!")