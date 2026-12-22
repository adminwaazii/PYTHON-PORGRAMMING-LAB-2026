import random
MyList=['anni','Beni','cervin','April','Eric','Fuji']
print(random.choice(MyList))
print(random.choices(MyList,k=4))
print(random.choices(MyList,k=2))
random.shuffle(MyList)
print(MyList)
print(random.randrange(4,1000))
