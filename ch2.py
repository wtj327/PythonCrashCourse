message = "Hello Python world!"
print(message)

name = "ada lovelace"
print(name.title())
print(name.upper())
print(name.lower())
name = name.upper()
print(name)

# The f method
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)
print(f"Hello, {full_name.title()}!")
message = f"Hello, {full_name.title()}!"
print(message)

# Adding a tab
name = "Tom Wang"
print(name)
name = "Tom\tWang"
print(name)
name = "Tom\nWang"
print(name)
print("Languages:\n\tPython\n\tC\n\tJavaScript")

# Stripping Whitespace
favourite_language = 'python '
favourite_language2 = 'java'
print(f"{favourite_language}{favourite_language2}")
favourite_language = favourite_language.rstrip()
print(f"{favourite_language}{favourite_language2}")














