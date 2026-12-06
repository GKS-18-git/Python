a=input("Enter a string:")
list=[]
for i in range(len(a)):
	if a.find(a[i])==i:
		print(a[i],":",a.count(a[i]))
