'''
file=open("marks.txt","w")
file.write("kiran:85\narjun:92\nsumanth:78\n")
file=open("marks.txt","r")
print(file.read().count("\n"))
file.close()
'''
'''
name = input("Enter student name: ")
marks = input("Enter marks: ")
with open("marks.txt", "a") as f:
    f.write(f"{name} - {marks}\n")
with open("marks.txt", "r") as f:
    lines = f.readlines()
    print("Total students:", len(lines))
    '''
filename="journal.txt"
with open(filename,"r") as file:
    lines=file.readlines()
    for line in lines:
        print(line.strip())
    print("Total students:",len(lines))