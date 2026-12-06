a=int(input("1 number:"))
b=int(input("2 number:"))
c=int(input("3 number:"))

if(a>b):
	if(a>c):
		print(a,"is larger")
	else:
		print(c,"is larger")
else:
	if(b>c):
		print(b,"is larger")
	else:
		print(c,"is larger")
