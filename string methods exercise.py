username = input("Enter your name :")
if len(username) > 12 :
    print("Your Username cant be more than 12 characters")
elif not username.find(" ") == -1 :
    print("Your username cant contain spaces")
elif not username.isalpha() :
    print("Your username must not not contain numbers")
else:
    print(f"Welcome {username}")
