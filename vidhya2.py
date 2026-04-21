'''n=int(input("enter a rows"))
for i in range (n):
      for j in range (i,n):
          print (" ",end=" ")
      for k in range (i):
          print ("*",end=" ")
i=t=n
sum=0
while t>0:
    d=t%10
    sum+=d
    t//10
if n%sum==0:
    print("it is harshard number")
else:
    print("it is not harshard number")

#spy number
n=int(input("enter a number"))
t=n
sum=0
prod=1
while t>0:
    d=t%10
    sum+=d
    prod*=d
    t//10
if sum==prod:
    print("spy no")
else:
    print("not a spy no")

n=int(input("enter a no:"))
t=n
c=0
while t>0:
    t//10
    c+=1
    print(c)
sum=0
while a>0:
    d=a%10
    sum+=d**c
if n==sum:
    print("armstrong no")
else:
    print("not armstrong no")
   
for i in range (1,11):
    if i==5:
        continue
    else:
        print(i)

for i in range(1,11):
     if i==5:
         break
     else:
         print(i)

i=10
while i>=0:
    print(i)
    i-=1
i=0
while i<=10:
    print(i)
    i+=2
'''


    
