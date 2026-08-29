menu = { "Pizza" : 3.00, "Nachos" : 4.5, "Popcorn" : 6.00, "Fries" : 2.50, "Chips" : 1.00, "Pretzel" : 3.50, "Soda" : 3.00, "lemonade" : 4.25} 
cart = [] 
total = 0 
print( "---------MENU----------" ) 
for key, value in menu.items(): 
    print(f"{key:10}: ${value:.2f}" ) 
print( "-----------------------" ) 
while True: 
    food = input( "Select an item (q to quit): " ) # Removed .lower() so it matches capitalized menu keys
    if food == 'q' : 
        break 
    elif menu.get(food) is not None: 
        cart.append(food) 
        print(food) 
print( "------------YOUR_ORDER-----------------" ) 
for food in cart: 
    total += menu.get(food) # Removed the extra '+ total' that ruined the math
    print(food, end=" ") 
print()
print(cart) 
print() 
print(f"Total is: ${total:.2f}" )
