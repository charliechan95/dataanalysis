Fruits = ['Apple', 'Banana', 'Cherry', 'Orange']

def add_fruit(fruit):
    Fruits.append(fruit)
    return Fruits 

def check_userprompt():

    user_prompt = input("Enter a fruit to add:")
    if user_prompt in Fruits:
        print(f"{user_prompt} is already in the list.")
    else:
        add_fruit(user_prompt)
        print(f"{user_prompt} has been added to the list.")
    return Fruits

check_userprompt()

print(Fruits)


    





Fruit_list = ['Kiwi', 'Mango', 'Pineapple']




Fruits.append('Grapes')
Fruits.append('Watermelon')
Fruits.append('Mango')


def print_fruit():
   
    for f in Fruits:
        if f in Fruit_list:
            print(f + " is in the fruit list")
        else:
            print(f + " is not in the fruit list")




New_List = []
for i in range(len(Fruits)):
    if Fruits[i] not in New_List:
        New_List.append(Fruits[i])

print(New_List)

Fruitdict = {'Fruit1' : 'Apple', 'Fruit2' : 'Banana', 'Fruit3' : 'Cherry'}
Maindict = {}
Fruitdict['Fruit4'] = 'Orange'
Fruitdict['Fruit1'] = 'Grapes'

Fruitdict.pop('Fruit2')
print(Fruitdict)




        
