# Python String Handling and Type Conversion - Exercises 1 to 4

## Exercise 1: Event Registration System

**Description:**
Collects user details for an event registration and displays
a registration summary.

**What it does:**
- Asks for full name, email address, age, and city of residence
- Removes unnecessary spaces with `strip()`
- Converts full name and city to Title Case with `title()`
- Converts email to lowercase with `lower()`
- Counts the number of characters in the full name with `len()`
- Displays a Registration Summary

**Concepts Used:** `input()`, `strip()`, `title()`, `lower()`, `len()`

**Example:**
- Full Name: neche joy
- Email: necjoy@gmail.com
- Age: 20
- City: Benin City
- Number of characters in full name: 8

---

## Exercise 2: Electricity Bill Calculation

**Description:**
Calculates the total electricity bill for a customer.

**What it does:**
- Asks for customer name, meter number, units consumed, and cost per unit
- Converts units consumed to `int`
- Converts cost per unit to `float`
- Calculates total cost: `units_consumed * cost_per_unit`
- Displays the Electricity Bill

**Concepts Used:** `int()`, `float()`, arithmetic, type conversion

**Example:**
- Units Consumed: 100
- Cost Per Unit: 50.5
- Total Cost: 5050.0

---

## Exercise 3: Text Analyzer

**Description:**
Analyzes a sentence entered by the user and shows different
versions and information about the text.

**What it does:**
- Asks the user to enter a sentence
- Removes unnecessary spaces with `strip()`
- Displays the text in Uppercase, Lowercase, and Title Case
- Counts total number of characters including spaces with `len()`
- Counts how many times letter 'a' appears with `count('a')`
- Displays first 5 characters with `[:5]`
- Displays last 5 characters with `[-5:]`

**Concepts Used:** `upper()`, `lower()`, `title()`, `strip()`, `len()`, `count()`, slicing

---

## Exercise 4: Username and Email Generator

**Description:**
Generates a username and a sample email address from a
student's name and graduation year.

**What it does:**
- Asks for first name, last name, and graduation year
- Removes unnecessary spaces with `strip()`
- Converts names to lowercase with `lower()`
- Extracts first 3 characters of first name with `[:3]`
- Extracts first 3 characters of last name with `[:3]`
- Extracts last 2 digits of graduation year with `[-2:]`
- Combines them to form a username
- Adds `@example.com` to form an email address

**Concepts Used:** `strip()`, `lower()`, slicing `[:3]`, `[-2:]`, string concatenation

**Example:**
- First Name: Chiamaka
- Last Name: Okonkwo
- Graduation Year: 2026
- Generated Username: chioko26
- Generated Email: chioko26@example.com

---

## How to Run

1. Open any Python editor e.g. VS Code, PyCharm, or Python IDLE
2. Open the exercise file you want to run
3. Click Run or press F5
4. Enter the details when asked

## Skills Learned
- Getting input from the user
- Cleaning input with `strip()`
- Changing case with `upper()`, `lower()`, `title()`
- Converting data types with `int()` and `float()`
- Using slicing to extract parts of a string
- Combining strings to create new values