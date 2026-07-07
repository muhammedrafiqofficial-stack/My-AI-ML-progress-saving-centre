name = input("What is your first name? :")
age = int(input("What is your age :"))
print(type(age))
any_number = int(input("Enter a number :"))
anyy_number = int(input("Enter a second number :"))
print(any_number + anyy_number)
print(any_number * anyy_number)
print(any_number - anyy_number)
print(any_number / anyy_number)
if any_number % 2 == 0 :
    print("This number is odd")
else:
    print("This number is even")
if age >= 18 :
    print("welcome welcome dear sir")
else:
    print("you should better study dear")
ask = input("Enter any (*), (/), (-), (+)")
if ask == "*" :
    print(5*5)
elif ask == "/" :
    print(5/5)
elif ask == "-" :
    print(5 - 5)
elif ask == "+" :
    print(5+5)
password = "Last Friday Night"
level = int(input("Give me your access level it should be 1 till 10 :"))
what = ("Enter the secret password :")
if level <= 10 and what == password:
    print("Access granted")

