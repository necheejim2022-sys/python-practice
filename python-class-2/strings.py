greeting = "good"
timeOfDay = "morning"
name = "Ne_nee"
print("greeting:", greeting  + timeOfDay + " " + name)

word = "python"
print("Word:", word)
print("Word:", word * 3)

#length of string
print(len(word))
print(word[0])
print(word[1])
print(word[2])
print(word[3])
print(word[4])
print(word[5])

#string slicing
print(word[0:3])
print(word[3:6])
print(word[0:6])

#string methods
# .upper() - This method converts all characters in a string to uppercase.
print(name.upper())

#.lower() - This method converts all characters in a string to lowercase.
print(greeting.lower())
#.capitalize() - This method capitalizes the first character of a string and converts the rest to lowercase.
print(timeOfDay.capitalize())
# .strip() - This method removes any leading and trailing whitespace characters from a string.
name_with_spaces = "   Ne_nee   "
print(name_with_spaces.strip())

# title() - This method capitalizes the first character of each word in a string.
message = "welcome to python programming class"
print(message.title())
#find() - This method returns the index of the first occurrence of a specified substring in a string. If the substring is not found, it returns -1.
print("Index of 'python':", message.find("python"))

#count() - This method returns the number of occurrences of a specified substring in a string.
fruit = "apple, banana, apple, orange, apple"
print("Number of 'apple' occurrences:", fruit.count("apple"))

#replace() - This method replaces all occurrences of a specified substring with another substring in a string.
print("Message after replacing 'python' with 'Java':", message.replace("python", "Java"))

