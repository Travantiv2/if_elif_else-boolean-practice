name = input("Print your name: ")
grade = int(input("What is your current grade for your class? (0-100):"))
attendance = input("Did you at least attend 90% of your classes this year? (Yes/No):")

if grade >= 90 and attendance == "Yes":
    print(f" Congratulations {name}! Since you are passing with a {grade} and has great attendance with a percentage of at least 90%, you qualify for honor roll!")
elif grade >= 90 and attendance == "No":
    print(f"Congrats {name}! You passed with a grade of {grade}! Unfortunaly you do not qualify for honor roll because your attendance was under 90%, try again next year!)")
elif grade >= 80 and attendance == "Yes":
    print(f"Congrats on passing with a grade of {grade} {name}! Lets try to raise it next year so you can fully qualify for honor roll!")
elif grade >= 80 and attendance == "No":
    print(f"You passed with a grade of {grade} {name}! Lets make sure we show up for more days next year so we can get both your grade and attendance up to get honor roll!")
elif grade >= 70 and attendance == "Yes":
    print(f"You barely scraped by this year with a grade of {grade} {name}! Lets work harder so we can get honor roll")
elif grade >= 70 and attendance == "No":
    print(f"You barely scraped by this year with a grade of {grade} {name}! Lets show up for more days so we can increase our chances of getting honor roll")
elif grade >= 60 and attendance == "Yes" or attendance == "No":
    print(f"I'm sorry {name}, you failed with a grade of {grade}. Lets work harder next year.")
else:
    print(f"{name}, you have failed the class and are inelgible for honor roll Try again next year.")
