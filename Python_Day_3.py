fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[1])

print(fruits[-1])
print(fruits[-2])


print(fruits[1:3])
print(fruits[2:])
print(fruits[-2:])


# fruits[3]="mango"

fruits.append("mango")
print(fruits)
fruits.insert(4, "blueberry")
print(fruits)
fruits.remove("blueberry")
print(fruits)

names = [1,2,2,3,3,4,4,5,5,"LKJH"]
abc =set(names)
print(abc)



person = dict(name="Lithish", age=20, city="New York")
print(person["age"])
person["email"] = "lithsh@gamil.com"
print(person)
person["age"] = 30
print(person)

person.pop("email")
person
del person["city"]
person.clear()





