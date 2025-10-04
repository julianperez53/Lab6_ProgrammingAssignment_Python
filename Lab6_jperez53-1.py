"""This program requests a username and password, then provides the security level of the user.
    Username, Password, and Security Level
    Author: Julian Perez
    Date: 09/29/2025
"""

usernames_passwords = {
    'guest': 'guest',
    'johnsmith': 'AwesomeP@ssword',
    'janedoe': 'amaZ1ngPassword',
    'bigboss': 'M3talG3ar?',
    'laracroft': 'T0mbR@ider'
}
usernames_security_level = {
    'guest': 4,
    'johnsmith': 3,
    'janedoe': 3,
    'bigboss': 2,
    'laracroft': 1
}

applications = {
    'desktop': ['Firefox', 'Notes', 'Calculator'],
    'employee_applications': ['Work Module', 'Schedule', 'Email', 'Teams'],
    'manager_applications': ['Change Schedule', 'Employee Search', 'Finance Report'],
    'ceo_applications': ['Send Announcement', 'Meeting Organizer', 'All Reports']
}

input_username = input("username: ")
if input_username not in usernames_passwords.keys():
    print('You are not a valid user of this program. Goodbye!')
    exit()

input_password = input("password: ")

for key, value in usernames_passwords.items():
    if key == input_username:
        if value == input_password:
            print(f'Hello, {key}. Your security level is {usernames_security_level.get(key)}.')
        else:
            print('Incorrect password given.')
            exit()

security_level = usernames_security_level.get(input_username)
if security_level >= 4:
    print("You have the lowest security level. You have access to these applications:")
    for key, value in applications.items():
        if type(value) == list:
            for application in value:
                print(application)
        security_level -= 1
        if security_level < 4:
            exit()
if security_level >= 3:
    print('You are an employee at this company. You have access to these applications:')
    for key, value in applications.items():
        if type(value) == list:
            for application in value:
                print(application)
        security_level -= 1
        if security_level < 2:
            exit()
if security_level >= 2:
    print('You are a manager at this company. You have access to these applications:')
    for key, value in applications.items():
        if type(value) == list:
            for application in value:
                print(application)
        security_level -= 1
        if security_level < 0:
            exit()
if security_level >= 1:
    print('You are the CEO of this company. You have access to these applications:')
    for key, value in applications.items():
        if type(value) == list:
            for application in value:
                print(application)
        security_level -= 1
        if security_level < -2:
            exit()