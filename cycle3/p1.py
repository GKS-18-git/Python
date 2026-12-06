name=list(input("Enter the name with comma separated:").split(","))
a=0
for i in name:
	a+=i.lower().count('a')
print("Number of 'a':",a)
