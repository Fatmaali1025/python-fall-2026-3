print ("Salam Alkom This is Fatma")
# hello.py - my first Python script

def greet(name):
    return f"Hello, {name}! Welcome to Python."

# Ask the user for their name
name = input("What is your name? ")
print(greet(name))

# Do some basic math
age = int(input("How old are you? "))
print(f"Next year you will be {age + 1}.")

# A simple loop
print("Counting to 5:")
for number in range(1, 6):
    print(number)

# A simple if/else
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")
    
    # A list of favorite foods
foods = []
for i in range(3):
    food = input(f"Favorite food #{i + 1}: ")
    foods.append(food)

print("Your favorite foods are:")
for food in foods:
    print(f"- {food}")