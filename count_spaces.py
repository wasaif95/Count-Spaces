sentence = input("Enter a sentence:")
count = 0
for letter in sentence :
    if letter == " ":
        count = count + 1
print ("spaces:", count)