d = {'e': 5, 'b': 2, 'd': 4, 'a': 1, 'c': 3}
print("Dictionary:", d)
asc = dict(sorted(d.items()))
print("Ascending:", asc)
desc = dict(sorted(d.items(), reverse=True))
print("Descending:", desc)
