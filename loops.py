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