#input=num1 , num2 , operator

num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
operator=input("Enter a operator: ")

if (operator=="+"):
    print(f"Addition of two numbers {num1+num2}")
elif(operator=="-"):
    print(f"Substraction of two numbers {num1-num2}")
elif(operator=="*"):
    print(f"Multiplication of two numbers {num1*num2}")
elif(operator=="/"):
    print(f"Division of two numbers {num1/num2}")
else:
    print("Invalid choice")
