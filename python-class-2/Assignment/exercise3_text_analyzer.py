   #Exercise3

#Text Analyzer
original_text = input("Enter a text: ")
#Text Analysis means to analyze the text and provide some statistics about it. In this code snippet, we will analyze the input text to determine the number of characters, words, and sentences it contains and also perform some basic string manipulations.
print("Upper_Case:",  original_text.upper())
print("Lower_Case:" , original_text.lower())
print("Title:" ,original_text.title())
print("Removing unnecessary Space: " , original_text.strip())
print("Total number of Character:", len(original_text))
print("Number of times 'a' appears:", original_text.lower().count('a'))
print("First (5) characters of the text:", original_text[:5])
print("Last (5) characters of the text:", original_text[-5:])




