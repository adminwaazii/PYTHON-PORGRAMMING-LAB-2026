with open("v1.txt","r") as f:
    lines=f.readlines()
print("Original lines:",lines)

stripped_lines=[line.strip() for line in lines]
print("Stripped lines:",stripped_lines)
