from datetime import datetime

current_year = datetime.now().year

name = input("Enter your name: ")
age = int(input("Enter your current age as a whole number: "))

age_difference_from_100 = 100 - age
print(f"Hello {name}, you will turn 100 years old in the year {current_year + age_difference_from_100}")

