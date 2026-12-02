print("Simple Calculator")
print("Choose: +  -  *  /")

num1 = float(input("Enter first number: "))
op = input("Enter operation: ")
num2 = float(input("Enter second number: "))

if op == "+":
    print("Answer:", num1 + num2)
elif op == "-":
    print("Answer:", num1 - num2)
elif op == "*":
    print("Answer:", num1 * num2)
elif op == "/":
    if num2 == 0:
        print("Error: you can't divide by zero")
    else:
        print("Answer:", num1 / num2)
else:
    print("Wrong operation. Use + - * /")