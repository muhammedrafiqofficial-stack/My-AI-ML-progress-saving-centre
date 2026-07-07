principal = 0
rate = 0
time = 0
while principal <= 0:
    princpal = float(input("Enter the principal amount: "))
    if principal <= 0:
        print("Principal cant be less than equal to zero")
while rate <= 0:
    rate = float(input("Enter the Interest Rate: "))
    if rate <= 0:
        print("Interest Rate cant be less than equal to zero")
while time <= 0:
    time = int(input("Enter the Time in years: "))
    if time <= 0:
        print("Time cant be less than equal to zero")
total = principal * 1 + pow((rate / 100), time)
print(f"Balance after {time} year/s: ${total: .2f} ")