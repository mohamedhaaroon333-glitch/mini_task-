"""Read a .txt file (paragraph), count lines, words, characters"""
with open("sample.txt","r") as file:
    content=file.read()
    print(content)
content=content.strip()
character=len(content)
words=len(content.split())
lines=len(content.splitlines())
print(f"The Number Of LInes Inside The file is {lines} ")
print(f"The Of characters Inside the File Is {character}")
print(f"The Number Of Words in the file is {words} ")
with open("summary.txt","w") as file:
    file.write(f"The number Of lines Inside The file Is {lines}")
    file.write(f"The Number OF characters Inside a file is {character}")
    file.write(f"the number of words in the file is {words}")
print("The Data Stored Succesfully")