file=open("example.txt","r")
print(file.readlines())
file.close()

'''
" (we have to save txt formate before run this code )"
'''
file=open("example.txt","w")
file.write("aiml internship")
file.close()
'''
'''
file=open("example.txt","a") #to add line we have use append
file.write("\n jp nagar 5th phase ")
file.close()
'''
'''
with open(r"C:\Users\mallikarjun\Downloads\download.jpg","rb") as f:
    image = f.read()
    print(image)

          