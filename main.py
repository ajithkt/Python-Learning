print("Enter a todo" ) #--> Strings can have single or double quotes.
user_input=input("Add entries: ")
print(user_input)

prompt = "Enter a todo: "
todo1=input(prompt)
todo2=input(prompt)

todos= [ todo1, todo2, 4, "hello", 'h1'] #--> This a a LIST
print(todos)
print(type(todos))
print(type(todo1))

title = input("Enter the title: ")
print("Length of the title is: ",len(title))

#While loop
prompt = "Enter a todo: "
while True:
    todo = input(prompt)
    print(todo)
    print("Next..")

#Methods - Methods are like functions; but they are attached to an object. Method can also have arguments.
prompt = "Enter a todo: "
todos = []
while True:
    todo = input(prompt)
    print(todo.capitalize()) # Capitalize is a method attached to String object. only first letter is capitalize.
    todos.append(todo)  # Append is a method attached to List object.
    print(todos)


print(dir(str))  #--> Will show all the methods of string
print(dir("ABC")) #--> Will show all the methods of string
print(dir(list))  #--> Will show all the methods of List
print(dir([]))  #--> Will show all the methods of List
a=[1,2,3]
print(dir(a))  #--> Will show all the methods of List
print(help(str.capitalize)) #--> To get more details about a method.
print(help("ABC".capitalize)) #--> To get more details about a method.


#To get a list of all builtin functions
import builtins
print(dir(builtins)) # --> Will show the list of all available builtin functions.
print(help(builtins.print)


