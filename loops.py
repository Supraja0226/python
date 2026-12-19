#print numbers from 1 to n 

n=int(input("Enter a number: "))
#while loop
i=1
while i<=n:
    print(i)
    i+=1
#for loop

for i in range(1,n+1):
    print(i)
    
#sum of N natural numbers

n=int(input("Give n value: "))

i=1
sum=0
while i<=n:
   sum=i+sum
   i+=1
print(sum)     

#print even numbers from 1 to n

n=int(input("Enter a number: "))
i=1
while i<=n:
    if i%2==0:
        print(i)
    i+=1
    
    
i = 10

while i >= 1:
    print(i)
    i -= 1
    
#Print odd numbers from 1 to 20
for i in range(1, 21, 2):
    print(i)
    

#Sum of numbers from 1 to 5
total = 0
for i in range(1, 6):
    total += i
print(total)
    
i=1
while i<=5:
    print("Hi")
    i+=1
    
i=5
while i>=1:
    print(i)
    i-=1
    
print("Loop ended here")

#Mulitiplication table 

n=5
i=1
while i<=10:
    print(n*i)
    i+=1
    
i=1
while i<=10:
    print(i**2)
    i+=1
 
i=1
while i<=5:
    print("Hi")
    if(i==3):
        break
    i+=1
       
i=1
while i<=5:
    if(i==3):
        i+=1
        continue
    print(i)
    i+=1
    
str="Hello, World!"
for char in str:
    if(char=='o'):
        print("o found")
        break
    print(char)
    
nums=[1,4,9,16,25,36,49,64,81,100] 

for el in nums:
    print(el)
    
for i in range(2,11,2):
    print(i)
    
for i in range(1,11,2):
    print(i)
    
num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial:", fact)



n = 12345
count = 0

while n > 0:
    count += 1
    n //= 10

print("Digits:", count)