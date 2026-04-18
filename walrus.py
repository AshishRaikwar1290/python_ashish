a = True
print(a:=False)

foods = list()
while(food := input("What food do you like?: ")) != "quit":
    foods.append(food)