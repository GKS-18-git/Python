a=int(input("Enter a number:"))
rev=0
n=a
while n>0:
	r=n%10
	n=n//10
	rev=rev*10+r
if(rev==a):
	print("Palindrome")
else:
	print("Not Palindrome")
