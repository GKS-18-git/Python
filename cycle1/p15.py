a=int(input("Enter a number:"))
odd=0
even=0
n=a
while n>0:
	r=n%10
	if (r%2==0):
		even+=1
	else:
		odd+=1
	n=n//10
print("Number of Odd Digits:",odd)
print("Number of Even Digits:",even)
