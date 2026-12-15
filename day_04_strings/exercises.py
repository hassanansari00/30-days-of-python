# ==========================================
# Day 4: String Manipulation Practice
# ==========================================

# 1. Concatenate 'Thirty', 'Days', 'Of', 'Python' into a single string
words = ["Thirty", "Days", "Of", "Python"]
sentence = " ".join(words)
print(sentence)

# 2. Concatenate 'Coding', 'For', 'All' into a single string
word_list = ["Coding", "For", "All"]
print(" ".join(word_list))

# 3 & 4. Declare `company` and print it
company = "Coding For All"
print(company)

# 5. Print the length of `company`
print(len(company))

# 6 & 7. Convert `company` to uppercase and lowercase
print(company.upper())
print(company.lower())

# 8. Format `company` using capitalize(), title(), and swapcase()
print(company.capitalize())
print(company.title())
print(company.swapcase())

# 9. Slice out the first word ('Coding') from `company`
print(company[0:6])

# 10. Check if `company` contains 'Coding'
print("Coding" in company)
print(company.find("Coding"))

# 11. Replace 'Coding' with 'Python' in `company`
print(company.replace("Coding", "Python"))

# 12. Replace 'Everyone' with 'All' in 'Python for Everyone'
phrase = "Python for Everyone"
print(phrase.replace("Everyone", "All"))

# 13. Split 'Coding For All' by spaces
print(company.split())

# 14. Split comma-separated company names
companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(companies.split(", "))

# 15. Character at index 0 in `company`
print(company[0])

# 16. Last index and character of `company`
last_index = len(company) - 1
print(last_index, company[last_index])

# 17. Character at index 10 in `company`
print(company[10])

# 18. Acronym for 'Python For Everyone'
acronym_pfe = phrase[0] + phrase[7] + phrase[11]
print(acronym_pfe)

# 19. Acronym for 'Coding For All'
acronym_cfa = company[0] + company[7] + company[11]
print(acronym_cfa)

# 20. First occurrence index of 'C' in `company`
print(company.index("C"))

# 21. First occurrence index of 'F' in `company`
print(company.index("F"))

# 22. Last occurrence index of 'l' in 'Coding For All People'
people_str = "Coding For All People"
print(people_str.rfind("l"))

# 23 & 26. First occurrence index of 'because'
conjunction = "You cannot end a sentence with because because because is a conjunction"
first_because = conjunction.index("because")
print(first_because)

# 24. Last occurrence index of 'because'
last_because = conjunction.rindex("because")
print(last_because)

# 25 & 27. Slice out 'because because because'
phrase_end = conjunction.rindex("because") + len("because")
print(conjunction[:first_because] + conjunction[phrase_end:])

# 28. Check if `company` starts with 'Coding'
print(company.startswith("Coding"))

# 29. Check if `company` ends with 'coding' (case-sensitive)
print(company.endswith("coding"))

# 30. Strip leading and trailing spaces
padded = "   Coding For All      "
print(padded.strip())

# 31. Check valid Python identifiers with isidentifier()
print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

# 32. Join list with ' # '
frameworks = ["Django", "Flask", "Bottle", "Pyramid", "Falcon"]
print(" # ".join(frameworks))

# 33. Separate lines using newline (\n)
print("I am enjoying this challenge.\nI just wonder what is next.")

# 34. Format table using tab (\t)
print("Name\t\tAge\tCountry\t\tCity")
print("Asabeneh\t250\tFinland\t\tHelsinki")

# 35. Format circle area output
radius = 10
area = int(3.14 * radius ** 2)
print(f"The area of a circle with radius {radius} is {area} meters square.")

# 36. Format arithmetic operations for 8 and 6
a, b = 8, 6
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")