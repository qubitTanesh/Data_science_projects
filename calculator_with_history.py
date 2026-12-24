import math as mt
HISTORY_FILE = 'history.txt'

def show_history():
    file = open(HISTORY_FILE, 'r')
    lines = file.readlines()
    if len(lines) == 0:
        print("No history found.")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()
   
def clear_history():
    file = open(HISTORY_FILE, 'w')
    file.close()
    print("History cleared.") 

def save_to_history(equation, result):
    file = open(HISTORY_FILE, 'a')
    file.write(equation + " = " + str(result) + "\n")
    file.close()
    
def calculator (user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. Please enter in the format: number operator number")
        return
    num1 = float(parts[0])
    operator = parts[1]
    num2 = float(parts[2])
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    elif operator == '^':
        result = mt.pow(num1, num2)
    elif operator == 'sqrt':
        if num1 < 0:
            print("Error: Cannot take the square root of a negative number.")
            return
        result = mt.sqrt(num1)
    elif operator == 'log':
        if num1 <= 0:
            print("Error: Cannot take the logarithm of a non-positive number.")
            return
        result = mt.log(num1)
    else:
        print("Invalid operator. Please use +, -, *, /, ^, sqrt, or log (for square root and logarithm put an extra 0 at the end).")
        return
    if int(result) == result:
        result = int(result)
    print(f"Result: {result}")
    save_to_history(user_input, result)

def main():
    print("Welcome to the calculator with history!, type history, clear, or exit to manage history.")
    while True:
        user_input = input("Enter calculation (or 'history', 'clear', 'exit'): ")
        if user_input.lower() == 'exit':
            break
        elif user_input.lower() == 'history':
            show_history()
        elif user_input.lower() == 'clear':
            clear_history()
        else:
            calculator(user_input)
main()            
