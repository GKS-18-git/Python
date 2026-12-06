a=input("Enter a string:")
b=a[0]+a[1:len(a)].lower().replace(a[0].lower(),'$')
print(b)
