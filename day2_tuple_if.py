# tuple

name=('jaison','baburaj')
print(name)
print(type(name))
print(len(name))

# append in tuple

a=("deva","vikram","sk","vijay")
b=(list(a))
b.append("ajith")
a=tuple(b)
print(a)

# set

value={100,200,300,100,400,500}
print(value)

value.add(700)
print(value)

value.remove(100)
print(value)

# intersection,difference
a={10,20,30}
b={5,10,20}
print(a&b)
print(a-b)

# dictionaries

employee={
    "name":"keerthi",
    "age":"26",
    "department":"data analyst"
    }
print(employee)


print(employee['name'])



