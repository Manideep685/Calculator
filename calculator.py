HISTORY_FILE = "history.txt"

def Show_History():
    try:
        file = open(HISTORY_FILE, "r")
        lines = file.readlines()
        file.close()

        if len(lines) == 0:
            print("No history found")
        else:
            for line in reversed(lines):
                print(line.strip())
    except FileNotFoundError:
        print("No history file found")

def Clear_History():
    open(HISTORY_FILE, "w").close()
    print("History cleared.")

def Save_in_History(equation, result):
    file = open(HISTORY_FILE, "a")
    file.write(equation + " = " + str(result) + "\n")
    file.close()

def calculate(user_input):
    part = user_input.split()
    if len(part) != 3:
        print("Invalid syntax. Example: 8 + 8")
        return

    num1 = float(part[0])
    op = part[1]
    num2 = float(part[2])

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            print("Cannot divide by 0")
            return
        result = num1 / num2
    else:
        print("Invalid operator. Use +, -, *, /")
        return

    if result.is_integer():
        result = int(result)

    # No space in output
    print("Result:" + str(result))
    Save_in_History(user_input, result)

def main():
    print("---- SIMPLE CALCULATOR (+ - * /) ----")
    while True:
        user_input = input("Enter a command: ").strip()

        if user_input == 'exit':
            print("Goodbye 👋")
            break
        elif user_input == 'history':
            Show_History()
        elif user_input == 'clear':
            Clear_History()
        else:
            calculate(user_input)

main()