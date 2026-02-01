

a = int(input("Enter number: "))
b = a//1000 #1
p = a//100
k = p%10 #2
c = a//10
z = c%10 #3
r = a%10 #4

sum = 0

if r % 2 != 0 :
    sum = sum + r
    

print (sum)
