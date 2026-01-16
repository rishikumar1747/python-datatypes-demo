# datatypes_demo.py

# 1) Declare variables of different types
num_int = 25              # int
num_float = 12.5          # float
text = "Hello Python"     # string
is_active = True          # boolean

# 2) Print the type of each variable using type()
print("---- Variable Types ----")
print("num_int =", num_int, "| Type:", type(num_int))
print("num_float =", num_float, "| Type:", type(num_float))
print("text =", text, "| Type:", type(text))
print("is_active =", is_active, "| Type:", type(is_active))

# 3) Perform arithmetic operations using numeric variables
print("\n---- Arithmetic Operations ----")
print("Addition:", num_int + num_float)
print("Subtraction:", num_int - num_float)
print("Multiplication:", num_int * num_float)
print("Division:", num_int / num_float)
print("Modulus (int % 3):", num_int % 3)

# 4) Convert string input to integer and float using type casting
print("\n---- Type Casting with Error Handling ----")
user_input = input("Enter a number (can be int/float): ")

try:
    int_value = int(user_input)         # Convert string to int
    float_value = float(user_input)     # Convert string to float

    print("Integer value:", int_value, "| Type:", type(int_value))
    print("Float value:", float_value, "| Type:", type(float_value))

except ValueError:
    print("Invalid input! Please enter a valid number (example: 10 or 10.5).")

# 5) Concatenate strings and numbers properly
print("\n---- Concatenation ----")
age = 22
name = "Rishi"

# Correct concatenation using str()
print("My name is " + name + " and my age is " + str(age))

# Better way using f-string
print(f"My name is {name} and my age is {age}")

# 6) Demonstrate dynamic typing by reassigning variable values
print("\n---- Dynamic Typing Demo ----")
value = 100
print("value =", value, "| Type:", type(value))

value = "Now I am a string"
print("value =", value, "| Type:", type(value))

value = 45.6
print("value =", value, "| Type:", type(value))

value = False
print("value =", value, "| Type:", type(value))