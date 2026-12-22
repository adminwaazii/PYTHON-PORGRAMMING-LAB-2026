a=[1,4,5]
b=[5,2,3]

if len(a)==len(b):
    print("Same length")
else:
    print("not same length")
if sum(a)==sum(b):
    print("same sum value")
else:
    print("not same sum value")
if set(a) & set(b):
    print("same value exist")
else:
    print("no same value exist")
