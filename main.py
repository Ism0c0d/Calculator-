def addition(x,y):
    result = x + y
    print(f"{x} + {y} = {result}")
    return result

def subtraction(x,y):
    result = x - y
    print(f"{x} - {y} = {result}")
    return result

def multiplication(x,y):
    result = x * y
    print(f"{x} * {y} = {result}")
    return result

def division(x,y):
    result = x / y
    print(f"{x} / {y} = {result}")
    return result

def operation(z,x,y):
    if z == "+":
        result = addition(x, y)
        return result
    elif z == "-":
        result = subtraction(x, y)
        return result
    elif z == "*":
        result = multiplication(x, y)
        return result
    elif z == "/":
        result = division(x, y)
        return result
    else:
        print("Wrong Operator.")

def calculator():
    while True:
        operator = input("choose an operation(+ - * /): ")
        first_number = int(input("what is your first number?: "))
        second_number = int(input("What is your second number?: "))
        result = operation(operator, first_number, second_number)
        while True:
            choice = input("Type 'y' to continue the operation or 'n' to start again.")
            if choice == "y":
                operator = input("choose an operation(+ - * /): ")
                next_num = int(input("What is the next number?: "))
                result = operation(operator,result,next_num)
            else:
                break

calculator()