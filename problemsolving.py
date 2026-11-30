#area of the circle

radius=float(input("Enter the radius of the circle:"))
area=3.14*radius*radius

#area=3.14*(radius**2)

print("The area of the circle is:",area)

#quadraric equations

a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
c=int(input("Enter the value of c:"))

root1=0
root2=0
d=(b**2)-4*a*c
root1=(-b+(d**0.5))/(2*a)
root2=(-b-(d**0.5))/(2*a)

print(f"Roots:({root1},{root2})")


#swapping of two numbers with using temp variable
a=int(input("Enter a value: "))
b=int(input("Enter b value: "))

temp=a
a=b
b=temp

print("The value of a:",a)
print("The value of b:",b)

#swapping of two numbers without using temp variable

a=int(input("Enter a num: "))
b=int(input("Enter a num: "))
b=b+a
a=b-a 
b=b-a 
print("The value of a: ",a)
print("The value of b: ",b)


