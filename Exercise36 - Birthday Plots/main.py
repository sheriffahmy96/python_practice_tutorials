# This exercise is Part 4 of 4 of the birthday data exercise series.
# Install & use the bokeh Python library to plot a histogram of which months the scientists have birthdays in! 
# Just parse out the months, & draw your histogram.

import textwrap, json, string, datetime, bokeh
from datetime import datetime
from collections import Counter

birthdays = {}
with open('birthday.json', 'r') as read:
    birthdays = json.load(read)

# class InvalidChoiceError(Exception):
#     pass
# class InvalidNameError(Exception):
#     pass
# class FullNameError(Exception):
#     pass
# class InsufficientLettersError(Exception):
#     pass
# class BirthdayFormatError(Exception):
#     pass
# class BirthdayInTheFutureError(Exception):
#     pass
# 
# def write_birthday():
#     try:    
#         user_writes_birthday = textwrap.dedent(input("Enter the person's birthday to add to our birthday dictionary " \
#         "in this format MM/DD/YYYY ---> ")).strip()
#         format_date = "%m/%d/%Y"
#         birthday_chars = ['1','2','3','4','5','6','7','8','9','0','/']
#         if len(user_writes_birthday) != 10:
#             raise BirthdayFormatError
#         if user_writes_birthday[2] != '/' or user_writes_birthday[5] != '/':
#             raise BirthdayFormatError
#         if user_writes_birthday[0] not in ['0','1']:
#             raise BirthdayFormatError
#         if int(user_writes_birthday[0]) >= 1 and int(user_writes_birthday[1]) >= 3:
#             raise BirthdayFormatError
#         if user_writes_birthday[3] not in ['0','1','2','3']:
#             raise BirthdayFormatError
#         if int(user_writes_birthday[3]) >= 4:
#             raise BirthdayFormatError
#         if int(user_writes_birthday[3]) == 3 and int(user_writes_birthday[4]) >= 2:
#             raise BirthdayFormatError
#         if user_writes_birthday[6] not in ['1','2']:
#             raise BirthdayFormatError
#         if datetime.strptime(user_writes_birthday, format_date) > datetime.now():
#             raise BirthdayFormatError
#         for _ in user_writes_birthday:
#             if _ not in birthday_chars:
#                 raise BirthdayFormatError 
#         return user_writes_birthday
#     except BirthdayFormatError:
#         print("\nPlease enter a valid birthday in this format MM/DD/YYYY.\n")
#         return write_birthday()
#     except BirthdayInTheFutureError:
#         print("\nThe birthday needs to be in the past.\n")
#         return write_birthday()
# 
# 
# def write_name():
#     try:
#         user_writes_name = input("Enter the person's first & last names to our birthday dictionary ---> ").title().strip()
#         user_writes_name = user_writes_name.split()
#         if len(user_writes_name) < 2:
#             raise FullNameError
#         if len(user_writes_name[0]) <=2 or len(user_writes_name[-1]) <=2:
#             raise InsufficientLettersError
#         user_writes_name = " ".join(user_writes_name)
#         all_letters = string.ascii_letters + ' '
#         for _ in user_writes_name:
#             if _ not in all_letters:
#                 raise InvalidNameError
#         return user_writes_name
#     except InvalidNameError:
#         print("\nPlease enter a valid name using letters only.\n")
#         return write_name()
#     except FullNameError:
#         print("\nThe name should include first name + last name.\n")
#         return write_name()  
#     except InsufficientLettersError:
#         print("\nEach name should include more than 2 letters.\n")
#         return write_name()  
# 
# def read_name():
#     try:
#         birthday_dictionary_keys = birthdays.keys()
#         birthday_dictionary_keys = "\n".join(birthday_dictionary_keys)
#         print(f">>> Welcome to the birthday dictionary. We know the birthdays of\n{birthday_dictionary_keys}")
#         user_reads = input("\n>>> Who's birthday do you want to look up? ---> ").title().strip()
#         user_reads = user_reads.split()
#         user_reads = " ".join(user_reads)
#         print(f"\n{user_reads}'s birthday is {birthdays[user_reads]}.")
#     except KeyError:
#         print("\nPlease correctly enter the names for folks listed in our birthday dictionary.\n")
#         return read_name()
# 
# while True:
#     try:
#         user_reads_or_writes = input("Enter '1' to find someone's birthday or '2' to add a new birthday ---> ")
#         if user_reads_or_writes not in ('1', '2'):
#             raise InvalidChoiceError   
#         elif user_reads_or_writes == '1':
#             user_reads = read_name()
#             exit()
#         else:        
#             user_writes_name = write_name()
#             user_writes_birthday = write_birthday()
#             birthdays[user_writes_name] = user_writes_birthday
#             with open('birthday.json', 'r+') as append:
#                 json.dump(birthdays, append) 
#             exit()
#     except InvalidChoiceError:
#         print("\nInvalid choice.\n")

months_num_to_string = {'01' : 'January', '02' :'February', '03' : 'March', '04' : 'April', '05' : 'May', '06' : 'June', '07': 'July', '08': 'August', '09' : "September", '10' : 'October', '11' : 'November', '12' : 'December'}
birthday_months_in_numbers = []
birthday_months_in_words = []

def count_birthday_months():
    birthday_values = birthdays.values()
    for _ in birthday_values:
        birthday_months_in_numbers.append(_[0] + _[1])
    for _ in birthday_months_in_numbers:
        if _ in months_num_to_string.keys(): 
            birthday_months_in_words.append(months_num_to_string[_])
    print(Counter(birthday_months_in_words))

count_birthday_months()


# import at least 3 things to make bokeh plots work
from bokeh.plotting import figure, show, output_file
from bokeh.models import SingleIntervalTicker

# we specify an HTML file where the output will go
output_file("plot.html")

# create lists for x, y-axis values
counter_dict = Counter(birthday_months_in_words)
counter_dict_keys = list(counter_dict.keys()) # x-axis
counter_dict_values = list(counter_dict.values()) # y-axis

# load our x and y data
x_categories = list(months_num_to_string.values()) # required for categorical data (no need if both variables are quantitative)
x = counter_dict_keys
y = counter_dict_values

# create a figure
p = figure(x_range=x_categories, height=350, width=800, title="Birthday Month Count of Famous Scientists")

# increment the y-axis by 1 (not 0.5 default)
p.yaxis.ticker = SingleIntervalTicker(interval=1)

# create histogram
p.vbar(x=x, top=y, width=0.5)

# render plot
show(p)