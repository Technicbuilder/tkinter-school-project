import json
import os

"""
This file was initially made for the check function below however it became the home
for the rest of my utility functions that i use a lot elsewhere
"""

def check(username, password):
    """
    Checks username and password against current usernames and passwords
    returns True if there is a match, False if not
    """
    
    try:
        filepath = os.path.join(os.path.dirname(__file__), 'account_deets.json')
        with open(filepath, 'r') as f:
            data = json.load(f)
        
    except FileNotFoundError:
        print('File not Found')
        data = []
        
    except Exception as e:
        print(f'Unexpected error occured: {e}') 
        data = [] 
    
    for accounts in data:
        if accounts['username'] == username and accounts['password'] == password:    
            return True

    return False


"""
Functions below this are utility functions, they are in this file for no specific reason (I should have made another file) - they just live here now i guess
They like the check() function above are number checkers to confirm user inputs and to handle any invalid input (input validation)
"""

def check_number(number):
    try:
        int(number)
        return True, ''
    except ValueError:
        return False, ''

def check_username_length(username):
    if len(username) > 20:
        return False, 'Username surpasses 20 characters'
    return True, ''

def check_password_strength(password):
    if len(password) <= 3:
        return False, 'Password is too short'
    return True, ''
    
def age_check(age):
    try:
        integer_age = int(age)
    except ValueError:
        return False, 'Number provided is not an integer'
        
    if integer_age < 0 or integer_age > 120:
        return False, 'The valid age range is 15 -> 120'
    
    if integer_age < 15:
        return False, 'You must be 15 or older'
    return True, ''
    
def check_money(money):
    try:
        float_money = float(money)
        decimal = str(float_money).split('.')[1] if '.' in str(float_money) else ''
        if len(decimal) > 2:
            return False, 'Please enter your money up to 2 decimal places'
    except ValueError:
        return False, 'Number provided is not a decimal or integer'
    
    if float_money < 0:
        return False, 'Please enter a positive amount of money'
    return True, ''

def check_phone(phone):
    if len(phone) != 13:
        return False, 'Phone number provided not 13 digits (including space)'
    
    if phone[5] != ' ':
        return False, 'Phone number provided not in the correct format (No space)'
    
    temp_number = phone[:5] + phone[6:]
    
    if not temp_number.isdigit():
        return False, 'Phone number provided contains non number characters'
    return True, ''

def check_deets(username, password, money, age, phone):
    validations = {
        'username': (check_username_length, username),
        'password': (check_password_strength, password),
        'money': (check_money, money),
        'age': (age_check, age),
        'phone': (check_phone, phone)
    }
    
    for fields, (validation_checks, values) in validations.items():
        valid, reason = validation_checks(values)
        if not valid:
            return False, reason
    return True, ''


def check_existence(username, password, money, age, phone):
    fields = [
        (username, 'a Username'),
        (password, 'a Password'),
        (money, 'an amount of money'),
        (age, 'your age'),
        (phone, 'your phone number')
    ]
    
    for field_value, field_name in fields:
        if not field_value:
            return False, field_name
    return True, ''

"""
Load and dump files used so that i dont have to re create the following code many times over
"""

def load_file(file, type):
    abs_filepath = os.path.join(os.path.dirname(__file__), file)
    
    with open(abs_filepath, type) as f:
        data = json.load(f)
    
    return data

def dump_file(file, type, data_to_dump):
    abs_filepath = os.path.join(os.path.dirname(__file__), file)
    
    with open(abs_filepath, type) as f:
        json.dump(data_to_dump, f, indent=4)
