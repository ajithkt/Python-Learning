#List and string have similarity. They are treated as Sequences of objects
for char in "meals":  #--> String is a sequence of characters
    print(char.capitalize())
print("Bye!!")

meals = ["pasta", "pizza", 'salads'] #--> Here List is a sequence of strings
for st in meals:
    print(st.capitalize())
print("Bye!!")


#enumerate() function takes an iterable and returns an iterator that yields pairs of (index, value) for each element.
meals = ["pasta", "pizza", 'salads']

for index,str_value in enumerate(meals):
    print(index, str_value)