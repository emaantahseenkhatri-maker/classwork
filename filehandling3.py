file = open("Codingal.txt", "r")
Counter = 0

Content = file.read()
colist = Content.split("\n")
for i in colist:
    if i:
        Counter += 1
print("This is the number of lines in the file")
print(Counter)