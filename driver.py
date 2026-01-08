import hypotenuse

QUIT = 6
MAX = 6
MIN = 1

def my_sum(a, b):
    return a + b

def my_multiply(a, b):
    return a * b

def my_divide(a, b):
    if (b != 0):
        return a / b
    print("Denominator can not be 0")
    return 0

def my_subtract(a, b):
    return a - b

# Main function
while(True):
    # Take and validate input
    try:
        uInput = int(input("CALCULATOR select an option:\n1) Add\n2) Subtract\n3) Multiply\n4) Divide\n5) Hypotenuse\n6) Quit\n"))
    except:
        print("Invalid input")
        uInput = MIN # So the match statement has a value to work with
    else:
        if (uInput > MAX or uInput < MIN):
            print("Option out of bounds")
        elif (uInput != QUIT):
            try:
                num1 = float(input("Please enter the first number: "))
            except:
                print("Invalid input")
                num1 = 0
            
            try:
                num2 = float(input("Please enter the second number: "))
            except:
                print("Invalid input")
                num2 = 0

    # Calculate result
    match uInput:
        case 1:
            result = my_sum(num1, num2)
        case 2:
            result = my_subtract(num1, num2)
        case 3:
            result = my_multiply(num1, num2)
        case 4:
            result = my_divide(num1, num2)
        case 5:
            result = hypotenuse.calculate_hypotenuse(num1, num2)
        case 6:
            break
        case _:
            result = "UNKNOWN INPUT"

    print(f"\nResult is {result}\n")    

print("Thank you for using calculator")
