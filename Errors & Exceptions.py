"""Improve previous file program: handle missing file, invalid input, division by zero with clear error messages"""
try:
    file_name=input("enter Your file name ")
    with open(file_name,"r") as file:
        content=file.read()
    print(f"Content Inside The file Is {file_name}")
    print(content)
    content=content.strip()
    characters=len(content)
    lines=len(content.splitlines())
    words=len(content.split())
    number=int(input("\n Number divied To a Word Count"))
    average=words/number
except FileNotFoundError:
    print("The Given File Is Not Found")
except ZeroDivisionError:
    print("Input Can't br zero")
except ValueError:
    print("Invalid Input")
else:
    print(f"The Numbers Of Characters is {characters}")
    print(f"The Number Of Lines {lines}")
    print(f"The Number Of words in it is {words}")
finally:
    print("Programed Is Excuted Successfully")

    