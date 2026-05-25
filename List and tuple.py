"""Given a list of marks, print: highest, lowest, average, count of passes (>=35). Then convert names list to uppercase using a comprehension."""
marks=[90,45,75,32,45,67]
names=["aaru","vel","saamy","vinyak","haaroon"]
highest=max(marks)
lowest=min(marks)
average=sum(marks)/len(marks)
passes=len([i for i in marks if i>=35] )
print("marks List:",marks)
print("highest marks:",highest)
print("lowerst Marks:",lowest)
print("average Marks:",average)
print(f"The Number of Subjects passed {passes}")


