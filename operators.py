#arithmetic operators
a=5
b=3

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) #remainder
print(a**b) #a a to power of b

#relational operators

a=10
b=20

print(a==b)
print(a!=b)
print(a>=b)
print(a>b)
print(a<=b)
print(a<b)

#assignment operators

num=10
num +=5
print("num :",num)
num=num-5
print(num)
num=num*5
print(num)
num=num/5
print(num)
num=num%5
print(num)
num=num**5
print(num)

#logical operators
print(not True)
print (not False)
print(not (a>b))

val1=True
val2=False
print("AND operator:", val1 and val2)
print("OR operator:", val1 or val2)

#membership operator

list=[1,2,3,4,5]
print(3 in list)
print (7 not in list)
print (3 not in list)
print(7 in list)

#identity operator
b=5
print(5 is b)
print(5 is not b)

a=7
print(7 is a)
print(7 is not a)

num1 = 1234

last_digit = num1 % 10
remaining = num1 // 10

print(last_digit)
print(remaining)


a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)      # True
print(a is c)      # False
print(a == c)      # True
print(a is not c)  # True

a = 15
b = 4

result = a ** 2 // b + a % b
print(result)

