n=int(input("Enter the limit:"))
a=0
b=1
print(a)
print(b)
i=2
while i<n:
	c=a+b
	print(c)
	i+=1
	a,b=b,c
