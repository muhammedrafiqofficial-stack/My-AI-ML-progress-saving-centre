thistuple = ("apple", "banana", "carrot")
print(thistuple)
print(len(thistuple))
#Comas are a must
newtuple = ("appple,")
print(type(newtuple))
tuple1 = ("A","B","C")
tuple2 = (1, 2, 3, 4,)
tuple3 = (True, False, True)
print(tuple1, tuple2, tuple3)
tuple = ("A", 2, False)
print(tuple)
print(type(tuple))
#Accesing tuple items
conttuple = ("A", "B", "C")
print(conttuple[0])
print(conttuple[0:2])
print(conttuple[:2])
print(conttuple[2:])
print(conttuple[-1:-2])
if "A" in conttuple:
    print(True)
#unpacking a uple 
mf = ("Apple ", "Banana", "Cherry", "Dickson")
(Apple, Banana, Cherry, Dickson) = mf
print(Apple)
print(Banana)
print(Cherry)
print(Dickson)
ntuple = ("a", "b", "c")
for x in range (len(ntuple)):
    print(ntuple[0])
nigtple = ("a", "b", "c", "d")
i = 0
while i < (len(nigtple)) :
    print(nigtple[1])
    i = i + 1
#Join tuple
a = ("a", "b", "c")
b = (1, 2, 3, 4, 5)
c = a + b
print(c)
d =  (1, 2, 3, 4, 5)
print(d * 2)
e = ("a", "b", "c", "d")
print(e.count(a))
print(e.index(a))