# Calculator

# Create functions
def add_numbers(num1,num2):
    sum = num1 + num2
    return sum

def subtract_numbers(num1,num2):
    result = num1 - num2
    return result

def multiply_numbers(num1,num2):
    result = num1 * num2
    return result

def divide_numbers(num1,num2):
    try:
        result = num1 / num2
        return result
    except ZeroDivisionError:
        print("Cannot divide with Zero")

print("Welcome to my Calculator")

# STARTING THE PROGRAMM 
while True:
    user_symbol = input("Select the math operation you want to perform ? ( +, -, *, / ):  ")
    while True:
        if  user_symbol in ("+", "-", "*", "/"):
            break
        else:
            user_symbol = input("Pick a math symbol ( +, -, *, / ): ")
    while True:
        try:
            user_num1 = float(input("Give me the 1st number: "))
            break 
        except ValueError:
            print("Please only numbers !")
    while True:
        try:
            user_num2 = float(input("Give me the 2nd number: "))
            break 
        except ValueError:
            print("Please only numbers !")
    user_decision = input(f"{user_num1} {user_symbol} {user_num2} = ... <- IS THAT CORRECT? : Y/N: ").lower()
    
    if user_decision == "y":
        if user_symbol == "+":
             result = add_numbers(user_num1,user_num2)
             print(result)
        elif user_symbol == "-":
             result = subtract_numbers(user_num1,user_num2)
             print(result)
        elif user_symbol == "*":
             result = multiply_numbers(user_num1,user_num2)
             print(result)
        elif user_symbol == "/":
             result = divide_numbers(user_num1,user_num2)
             if result is not None:
                 print(result)
             else:                
                continue
        user_new_decision = input("Want to make another calculation?: Y/N: ").lower()
        if user_new_decision == "y":
            continue
        else:
            print("Goodbye...")
            break 
    if user_decision == "n":
        continue
    else:
        print("Try to be more careful please! Let's go again")
        continue
    

                   
