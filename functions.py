# def happy_birthday(name,age):
#     print("Happy Birtday")
#     print(f"You are {name}")
#     print("Happy Birthday")
#     print(f"You are {age}")
# happy_birthday("MR", 20)
# happy_birthday("MR", 25)
# happy_birthday("MR", 29)
def display_invoice(username, amount, due ):
    print(f"Hello {username}")
    print(f"Your amount {amount} is due {due}")
    print("Please pay up your amount ")
display_invoice("Muhammed", 67.67, "12/9")

def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last
full_name = create_name("Bro", "Code")
print(full_name)