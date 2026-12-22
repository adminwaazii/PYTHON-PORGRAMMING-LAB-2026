words=input("Enter words separated by spaces:").split()

longest=max(words,key=len)

print("Longest word:",longest)
print("Length of longest word:",len(longest))
