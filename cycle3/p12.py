a=input("Enter a sentence:")
b=a.split(" ")
d={}
for word in b:
	if word in d:
		d[word]+=1
	else:
		d[word]=1

print(d)
