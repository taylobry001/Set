import time
my_hobbies = {'Sleeping', 'Playing games', 'Drawing', 5, }
hobbies_set = set(my_hobbies)
print(type(my_hobbies))

for hobbies in hobbies_set:
    print(5 in my_hobbies)

if my_hobbies == True:
    time.sleep(0.5)
    my_hobbies.discard('Sleeping')
    print("Sleep was removed")
else:
    time.sleep(1.99991)
    my_hobbies.discard('Playing games')
    print("Playing games was removed")

time.sleep(1)

while True:
    i = input("Add a new item to set: ")
    print(my_hobbies + i)
    r = input("Remove an item from set: ")



    my_hobbies.discard(r)
    my_hobbies.add(i)
    print(my_hobbies)
