'''try:
    file=open("sample.txt","r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("file not found,plz open exisiting file")
finally:
    if 'file' in locals():
        file.close()
        '''
        

try:
    file=open("sample.txt","r")
    print(file.read())
    file.close()
except Exception as e:
     print("an error occurred:", e)
