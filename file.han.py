import os
with open("demo.text","w")as file:
    file.write("my name is vivek kumar singh ")
    file.close()
with open("demo.text","r") as file:
    print(file.read())
    file.close()



f=open("demo.text","a")
f.write("\nvivek singh ")
f.close()

f=open("demo.text")
print(f.read())
f.close()

with open("Text","w") as file:
    file.write("with open method in file handling\npython\nprogramming\n")
with open("Text") as file:
   print( file.read())

   print("for loop:-method")
with open("text")as file:
   for line in file:
       if line.strip()=="python":
          print(line.strip(),"\n")

print("import os:- os.exists() method. its tell file present ya absent")

if os.path.exists("demo.text"):
    print("found\n")
else:
    print("not found\n")

print("readline():-its read 1st line only")    
with open("text")as file:
    print(file.readline(),"\n")


print("readlines():-its read all lines")
with open("Text")as file:
    print(file.readlines(),"\n")  

print("strip():method")
with open("text")as file:
    data=file.readlines()
    print(data[1].strip(),"\n") 
print("writelines([]):-method")
with open("Text","a")as file:
    file.writelines(["vivel\n","kumar\n","singh"])
with open("text")as file:
    print(file.read(),"\n")


with open("test")as file:
    print(file.readlines(),"\n")

print("tell() and seek() method:\ntell:-its give pointer location\nseek:-its move file location")
with open("text")as file:
    print(file.tell())
    print(file.read(1))
    print(file.tell())
    file.seek(0)
    print(file.read(10),"\n")


print('os.rename("old file","new file") method:- its rename previous file name',"\n")

print("try: except fileNotFoundError: method :- its handle error")
try:
    with open("text1")as file:
        print(file.read)
except FileNotFoundError:
    print("file not found","\n")

    