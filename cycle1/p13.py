n=int(input("Enter a number:"))
rev=0
a=n
while a>0:
	r=a%10
	a=a//10
	rev=rev*10+r
print("Reverse of",n,":",rev)
