foods = []
prices = []
total = 0
while True :
    food = input("Enter a Food to buy (q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = input(f"Enter the price of Food {food}: $")
        foods.append(food)
        prices.append(price)
print("-----YOUR CART-----")
for food in foods:
    print(food, end=" ")

for prices in price:
    total += price
    print(f"Your Total is: ${total}")