name=input("Enter Your name:")
employee_id=input("enter your employee id:")
dep=input("enter Your Depeartment:")
basic_salary=float(input("Enter Your Basic Salary:"))
performance_score=int(input("enter your performance out of 10:"))
if performance_score==10:
    bonus= basic_salary*0.25
elif performance_score <=9 and performance_score >=6:
    bonus=basic_salary*0.15
else:
    bonus=basic_salary*0.10
final_salary= basic_salary+bonus
print("DataBase of The Employee")
print(f"Name:{name}")
print(f"ID: {employee_id}")
print(f"depeartement: {dep}")
print(f"performance score : {performance_score}")
print(f"Final Salary: {final_salary:.2f}")
