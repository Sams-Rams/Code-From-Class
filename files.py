#Intro to files

#File access permissions
#r - read only
#w - write to file. If the file doesn't exist it will be created for you.
#If the file does exist, any existing information is discarded.
#a - append. This will write information beginning at the end of a file.


#Goal: Write user data to a file. Let's ask the user for a bunch of nouns.
#The user will state that they are finished by typing the word "quit".

#Like a guard, waiting for the definition (in this case quit) to appear
SENTINEL = "quit"

fd = open("nouns.txt", 'w')


#A line to start in case the user would like to quit before starting
user_input = input("Please enter a noun (enter quit if finished): ").lower()
while user_input != SENTINEL:
    fd.write(user_input + "\n")
    user_input = input("Please enter a noun (enter quit if finished): ")
    user_input = user_input.lower()

fd.close()

print("\n\n\n")

file_read = open("nouns.txt", 'r')

for line in file_read:
    print(line.strip())

file_read.close()