"""Write a script that takes user name & age, prints a formatted greeting and the year the user will turn 60."""
from datetime import datetime
name= input("Enter A Your Name:")
age=int(input("Enter Your Age:"))
current_year=datetime.now().year
left_years=60-age
remaining_years= current_year+left_years
print(f"Hello ! Welcome {name}")
print(f"You will Turn 60 At the year {remaining_years}")
