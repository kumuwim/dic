#1 masala
div1={
    "ism":"Kumush",
    "familya":"Baxriddinova",
    "yosh":13,
    "snf":7,
    "yil":2012
}
print(div1)

#2 masala
key=input("kalit kiriting: ")
print(div1.get(key))

#3 masala
print(div1.pop('ism'))
print(div1)

#4 masala
print(div1.keys())
print(div1.values())

#5 masala
for i in div1.items():
    print(i)