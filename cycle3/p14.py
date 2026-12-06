a=int(input("Enter the number of Elements in Dictionary 1:"))
d1={}
d2={}
for i in range(a):
	key=input("Enter the key:")
	value=input("Enter the value:")
	d1[key]=value

b=int(input("\nEnter the number of Elements in Dictionary 2:"))
for i in range(b):
	key=input("Enter the key:")
	value=input("Enter the value:")
	d2[key]=value

print(d1)
print(d2)
d1.update(d2)
print("Merged Dictionary:", d1)
