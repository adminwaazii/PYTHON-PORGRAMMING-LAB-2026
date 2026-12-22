text=input("Enter a line of text:")
words=text.split()
count={}

for word in words:
    count[word]=count.get(word,0)+1

print("word occurrences:")
for word,frequency in count.items():
    print(word,":",frequency)
