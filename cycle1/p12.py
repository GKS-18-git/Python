n=int(input("Enter a number:"))
sum=0
a=n
while a>0:
	r=a%10
	a=a//10
	sum+=r
print("Sum of digit of",n,":",sum)
