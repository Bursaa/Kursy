fruits=['apple', 'orange', 'pear', 'banana', 'apple']

print("START {}".format(1))
for i,fruit in enumerate(fruits):
    if i==3:
        break
    print(i)
    print(fruit)
print("STOP {}".format(1))

print()

print("START {}".format(2))
for fruit in fruits:
    if fruit=="orange":
        print("to jest orange")
        continue        ##powodje pominiecie
    print(fruit)
    if fruit=="banana":
        break

print("STOP {}".format(2))