
n=int(input("Enter the number:"))
a=b=n
arm=0
count=0
while a>0:
	a=a//10
	count+=1
while b>0:
	r=b%10
	mul=r**count
	arm+=mul
	b=b//10
if(arm==n):
	print("Armstrong")
else:
	print("Not Armstrong")
