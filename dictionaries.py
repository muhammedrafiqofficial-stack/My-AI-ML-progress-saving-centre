dictionary_1 = {
    "brand":"ford",
    "model":"mustang",
    "year":1964,
    "colours":["red","white","blue"]
}
print(dictionary_1)
print(dictionary_1["brand"])
print(len(dictionary_1))
print(type(dictionary_1))
#Access Dictionary Items
print(dictionary_1["model"])
print(dictionary_1.keys())
dictionary_1["new"] = "F-150"
print(dictionary_1)
print(dictionary_1.up({"Year":2026}))
#Add items
dictionary_1["colours"] = "Green"
print(dictionary_1)
dictionary_1.pop("model")
print(dictionary_1)
del dictionary_1["model"]
print(dictionary_1)
print((dictionary_1).clear)
for x in dictionary_1:
    print(x)
for x in dictionary_1:
    print(dictionary_1["model"])
for x in dictionary_1.values("value"):
    print(dictionary_1)