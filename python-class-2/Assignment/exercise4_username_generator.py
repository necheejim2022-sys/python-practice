#Exercise4


#UserName and Email Generator
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
graduation_year = input("Enter your graduation year: ")

#Tasks:
print("Full Name:", first_name.strip().lower() + " " + last_name.strip().lower())
print("Extract the fisrt (3) characters of the FirstName:" , first_name[:3])
print("Extract the fisrt (3) characters of the LastName:" , last_name[:3])
print("Exatract the last (2) digits of the graduation Year:", graduation_year[-2:])
print ("UserName:", first_name.strip().lower()[:3] + last_name.strip().lower()[:3])

print("genarated Email Address:", first_name.strip().lower()[:3] + last_name.strip().lower()[:3] + graduation_year[-2:] + "@gmail.com")