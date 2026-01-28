# Program to remove lines starting with any prefix

file1 = open("codingal3.txt",'r')
file2 = open('CodingalUpdated.txt', 'w')

# reading each line from original
# text file
for line in file1.readlines():
    # reading all lines that do not
    # begin with "coding"
    if not (line.startswith('Coding')):
        # printing those lines
        print(line)
        # storing only those lines 
        # that do not begin with "coding"
        file2.write(line)

file2.close()
file1.close()