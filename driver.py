import hypotenuse

def my_sum(a, b):
    return a + b

def my_multiply(a, b):
    return a * b

def my_divide(a, b):
    if (b != 0):
        return a / b
    return 0

def my_subtract(a, b):
    return a - b

# Main function
while(True):
    uInput = int(input("CALCULATOR select an option:\n1) Add\n2) Subtract\n3) Multiply\n4) Divide\n5) Hypotenuse\n6) Quit\n"))

    num1 = int(input("Please enter the first number: "))
    num2 = int(input("Please enter the second number: "))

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
        case 7:
            result = "UNKNOWN INPUT"

    print(f"Result is {result:.2f}\n")    
    

