number=[i for i in [-5,3,-2,5,-6,3] if i>=0]
print(number)

list=[n*n for n in [1,2,3]]
print(list)

vowels=['a','e','i','o','u','A','E','I','O','U']
s=str(input("enter the word:"))
word=[i for i in s if i in vowels]
print(word)

word=input("Enter the word:")
values=[ord(i) for i in word]
print(values)
