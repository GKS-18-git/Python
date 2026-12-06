a = list(map(int, input("Enter a list of integers:").split()))
apos = [i for i in a if i > 0]
print("List:", a)
print("Positive List:", apos)
n = int(input("Enter limit:"))
sq = [i*i for i in range(1, n+1)]
print("Square of", n, "numbers:")
print(sq)
string = input("Enter a String:").lower()
vowel = [i for i in string if i in ['a', 'e', 'i', 'o', 'u']]
print("Vowels:", vowel)
string = input("Enter a String:")
ordinal = [ord(i) for i in string]
print("Ordinal Values:", ordinal)
