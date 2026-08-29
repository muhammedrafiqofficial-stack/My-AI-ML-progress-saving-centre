def add(*args):
    total = 0
    for arg in args:
        total += arg
    return total

print(add(1,2,3,7,8,9,10))

def display_name(*args):
    for arg in args:
        print(arg, end=" ")

display_name("Albus", "Percival", "Wulfric", "Brian", "Dumbledore")

def print_address(**kwargs): 
   passstreet=" ", city=" ", 

