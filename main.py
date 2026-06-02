#Starting print
print("In this program I have checked how many times a character has appeared in a word.")

#Taking word and character input
string = str(input("Enter your own word: "))
char = input("Enter your own character: ")

#Assigning variable
i = 0
count = 0

#Nested loop
while (i < len(string)):
    if (string[i] == char):
        count = count+1
    i = i+1
print("The number of times the character", char ,"appeared in", string ,"is", count)
