def hello(greeting, title, first, last):
    print(f"{greeting} {title}{first} {last}")

hello("Hello", "Mr", "Spongebob", "Squarepants")

hello("Hello", title="Mr", first="Spongebob", last="Squarepants")

for x in range(1, 11):
    print(x, end=" ")

def get_phone(country, area, first, last,):
    return f"{country}-{area}-{first}-{last}"
phone_num = get_phone(country=1, area=234, first=5678, last=90)
print(phone_num)

