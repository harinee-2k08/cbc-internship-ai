# day-01/hello.py  - run from the repo folder:  python day-01/hello.py
import platform
from datetime import date

name = "Harinee"          # change to your name
goal = "I want to make a use of this internship that helps me in my career"   # change to your goal

print(f"Hi, I am {name}. Today is {date.today():%d %b %Y}.")
print(f"My goal for this internship: {goal}.")
print("Python version:", platform.python_version())
