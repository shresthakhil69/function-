# # 1.You have a list containing mixed data types represented as strings. Write a Python
# # program using a filter() and lambda function to keep only the alphabetic items
# # (letters only) and remove any numeric strings from the list."

items = ['sql', '123', 'python']
f = list(filter(lambda x:x.isalpha(),items))
print(f)

# # 2. You are managing an e-commerce inventory database. Given a list of product
# # dictionaries, write a Python program using a filter() and lambda function to
# # extract and display only the products that are currently in stock (instock: True)

products = [
{'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
{'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock':False}
]
f= list(filter(lambda x:x["instock"] == True,products))
for i in f:
    print(i["name"])

# # 3. Write a python function that calculates the sum of all numbers in a given range.
# # Requirements:
# #  Create a function named calculate_sum that takes two parameters: start
# # and end.
# #  Use a for loop to iterate through all numbers from start to end
# #  Return the total sum of all numbers in that range

def calculate_sum(start,end):
    sum = 0
    for i in range(start,end+1):
        sum+=i
    print(sum)
calculate_sum(1,5)

# # 4. Create a simple calculator program using Python functions.
# # Requirements:
# # Create four separate functions: add(), subtract(), multiply(), and divide()
# # Each function should take two numbers as parameters and return the result
# # Create a main calculator() function that:
# #  Displays a menu with options (Add, Subtract, Multiply, Divide, Exit)
# #  Takes user input to select an operation
# #  Gets two numbers from the user
# #  Calls the appropriate function based on user choice
# #  Displays the result
# #  Continues until the user chooses to exit
# # Handle division by zero error

def add(a,b):
    sum = a+b
    print(sum)
def subtract(a,b):
    sub = a-b
    print(sub)
def multiply(a,b):
    sum = a*b
    print(sum)
def divide(a,b):
    if b == 0:
        print("Invaild")
    sub = a/b
    print(sub)

def main():
    while True:
        user=input("Set your (Add, Subtract, Multiply, Divide, Exit): ").lower()
        if user == "add":
            add(a=int(input("Set your first number: ")), b=int(input("Set your second number:") ))
        elif user=="subtract":
            subtract(a=int(input("Set your first number: ")), b=int(input("Set your second number:") ))
        elif user=="multiply":
            multiply(a=int(input("Set your first number: ")), b=int(input("Set your second number:") ))
        elif user=="divide":
            divide(a=int(input("Set your first number: ")), b=int(input("Set your second number:") ))
        else:
            print("Thank you")
            break
main()

# 5. Given a list of course dictionaries, write a Python program using a lambda function
# to filter and display only those courses that belong to the 'history' genre
# .
course = [ {'title': 'Ancient Civilizations', 'genre': 'history'}, 
          {'title': 'Corporate Finance', 'genre': 'commerce'}, 
          {'title': 'Modern World History', 'genre': 'history'} ]

f = list(filter(lambda x : x["genre"]=="history",course))
for i in f:
    print(i["title"])

# 6. You have a list of blacklisted domains. Write a Python program using a lambda
# function to filter a list of emails and return only the ones that are considered spam
# those that match any domain in the blacklist.
emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net',
          'shyam.kumar@workcorp.com']
blacklist = ('@hooya.com', '@malware.net')

f = list(filter(lambda x:x.endswith(blacklist),emails ))
print(f)

# 7. Applying a 20% discount to all items in a shopping cart:
# price = [100, 50, 200, 75] implement using lambda function

price = [100, 50, 200, 75]
f = list(map(lambda x:x-(x*0.2),price))
print(f)
# 8. Create a function, skip_two that takes a list as input, and returns a list that: Starts
# with the second element of the input. While skipping every two elements. Does
# not keep any element whose index is greater than 11

def skip_two(s):
    z=[]
    for i in s[1:11:3]:
        z.append(i)
    print(z)

skip_two(s=[1,2,3,4,5,6,7,8,9])



# 9. Create a function, remove_at_idx, with the following features:
#  Takes a list as its first argument.
#  Takes a positive index as its second argument.
#  Removes the element at the given index and decreases the index of all
# subsequent elements by one.
#  Returns a new list.

def remove_at_idx(a,p):
    
    remove = a.pop(p)
    print(a)

remove_at_idx(a=[1,2,3,4],p=1)


# 10. You are developing a data-cleaning tool for a messaging application. The
# application collects user input which may contain special characters like @, #, !,
# %, etc., which could be problematic during processing or searching. To sanitize
# this input, your task is to replace all special characters with a # symbol, while
# keeping letters and digits unchanged. Write a Python program that:
#  Accepts a string input from the user.
#  Replaces all non-alphanumeric characters (special characters) with #.
#  Prints the cleaned string.

import string
def clean(a):
    s =string.punctuation
    new=""
    for i in range(len(a)):
        if a[i] in s:
             
             new+='#'
        else:
            new +=a[i]
    print(new)

clean(a="akhil!@$shrestha")


# 11. Write a Python program that implements a simple user registration and login
# system with the following requirements:
# Create a global dictionary called users_db to store user information. Implement a
# register_user(username, password, email) function that:
#  Checks if the username already exists and returns ‘Username
# already exists’ if it does
#  Stores the user's password and email in the database
#  Returns a success message in the format: Registration successful for
# {username}
# Implement a login_user(username, password) function that:
#  Returns ‘User not found’ if the username doesn't exist
#  Returns ‘Incorrect password’ if the password is wrong
#  Returns ‘Welcome back, {username}’ if login is successful
# Test the program by registering three users:
#  ram with password ‘ram123’ and email ‘ram@email.com’
#  shyam with password ‘shyam456’ and email ‘shyam@email.com’
#  hari with password ‘hari231’ and email ‘hari@email.com’
users_db=[]

def add():
    while True:
        name=input("Set your Username:").lower()
        password=input("Set your password:")
        email=input("Set your email:")
        
        for line in users_db:
             if name == line['name']: 
                print(f"{name} already exist")
                break
        else:
            users_db.append({"name":name, "password":password, "email":email})
            print("successful")
            break
def login(username,password):
    for line in users_db:
        if username == line['name'] and password == line['password']:
            print(f"Welcome back {username}")
        else:
            print("incorrect")

def main():
    while True:
        add()
        if len(users_db)==3:
            break
    login(username=input("Enter your username: "), password=input("Enter your password: "))
main()


# 12. Develop a Python program for managing product inventory using a dictionary
# stored in a list.
# 1. Initialize inventory as a list of dictionaries: [{'name': 'Laptop', 'price': 50000,
# 'quantity': 5}]
# 2. Menu options:
#  Add new product (name, price, quantity)
#  View all products in a formatted table
#  Update product details (by product name)
#  Delete a product
#  Calculate total inventory value
#  Exit
# 3. Ensure price and quantity are positive numbers
# 4. Prevent duplicate product names
# 5. Show confirmation messages for all operations


inventory =[{'name': 'Laptop', 'price': 50000,'quantity': 5}]

def add():
    while True:
        name = input("Name product: ")
        price = int(input("Price: "))
        quantity =int(input("Quantity: "))
        for check_name in inventory:
            if name == check_name['name']:
                print("Already exist product!")
        if price <0:
            print("Invaild price")
        else:
            inventory.append({'name':name, 'price':price, 'quantity':quantity})
            print("Successfull added!!")
            break
def display():
    for i , j in enumerate(inventory):
         print(i+1,":",j["name"],"|" "Rs",j["price"],"|",j["quantity"])

def update():
    search_name= input("Search for product: ")
    result = []
    for name in inventory:
        if search_name == name['name']:
            result.append(name)
        for i , j in enumerate(result):
            print(i+1,":",j["name"],"|",j["price"],"|",j["quantity"])
            change = input("What do you want to change(price or quantity and any other key to exit): ")
            if change == "price":
                change_price = int(input("New price: "))
                j["price"] = change_price
                break
            elif change == "quantity":
                change_quantity = int(input("New quantity: "))
                j["quantity"] = change_quantity
                break
            else:
                break
        else:
            print("Not found!")
    name = result

def delete():
    display()
    delete_ = (input("Delete product by name: "))
    for name in inventory:
        if delete_ == name['name']:
            inventory.remove(name)

def total():
    sum =0
    for name in inventory:
        sum+= name["price"]
    print("The total inventory value Rs",sum)
        
    
def main():
    while True:
        print()
        print("1.Add new product (name, price, quantity)")
        print("2.View all products in a formatted table")
        print("3.Update product details (by product name)")
        print("4.Delete a product")
        print("5.Calculate total inventory value")
        print("6.Exit")
        print()
        user = input("Enter your choice: ")
        user = int(user)
        if user ==1:
            add()
        elif user ==2:
            display()
        elif user ==3:
            update()
        elif user ==4:
            delete()
        elif user ==5:
            total()
        elif user == 6:
            print("Thank you!")
            break
        else:
            print("Invalid input")

main()

# 13. Build a contact management system using nested data structures.
# 1. Initialize contacts as: [{'name': ’Ram kc’, 'phone': '9801234567', 'email':
# 'ram@email.com'}]
# 2. Menu features:
#  Add contact (name, phone, email)
#  Display all contacts
#  Search contact by name
#  Update contact information
#  Delete contact
#  Sort contacts alphabetically
#  Exit
# 3. Validate phone number format (10 digits)
# 4. Validate email format (contains @ and.)
# 5. Prevent duplicate contacts
# Bidhata=Priyanka
# Rani = sambriddhi
# Arbin = nischay

# Contact Management System

contacts = [
    {'name': 'Ram kc', 'phone': '9801234567', 'email': 'ram@email.com'}
]

def valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def valid_email(email):
    return '@' in email and '.' in email

def contact_exists(name):
    for c in contacts:
        if c['name'].lower() == name.lower():
            return True
    return False

while True:
    print("\n--- Contact Management System ---")
    print("1. Add Contact")
    print("2. Display All Contacts")
    print("3. Search Contact by Name")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Sort Contacts Alphabetically")
    print("7. Exit")

    choice = input("Enter choice: ")


    if choice == '1':
        name = input("Enter name: ")

        if contact_exists(name):
            print("Contact already exists!")
            continue

        phone = input("Enter phone: ")
        if not valid_phone(phone):
            print("Invalid phone number!")
            continue

        email = input("Enter email: ")
        if not valid_email(email):
            print("Invalid email format!")
            continue

        contacts.append({'name': name, 'phone': phone, 'email': email})
        print("Contact added successfully")


    elif choice == '2':
        if not contacts:
            print("No contacts available")
        else:
            for c in contacts:
                print(c)

 
    elif choice == '3':
        name = input("Enter name to search: ")
        for c in contacts:
            if c['name'].lower() == name.lower():
                print(c)
                break
        else:
            print("Contact not found")

 
    elif choice == '4':
        name = input("Enter name to update: ")
        for c in contacts:
            if c['name'].lower() == name.lower():
                phone = input("Enter new phone: ")
                email = input("Enter new email: ")

                if valid_phone(phone) and valid_email(email):
                    c['phone'] = phone
                    c['email'] = email
                    print("Contact updated")
                else:
                    print("Invalid data")
                break
        else:
            print("Contact not found")

    
    elif choice == '5':
        name = input("Enter name to delete: ")
        for c in contacts:
            if c['name'].lower() == name.lower():
                contacts.remove(c)
                print("Contact deleted")
                break
        else:
            print("Contact not found")

    
    elif choice == '6':
        contacts.sort(key=lambda x: x['name'].lower())
        print("Contacts sorted alphabetically")


    elif choice == '7':
        print("Exiting program...")
        break

    else:
        print("Invalid choice")
