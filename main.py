#COURSE 1
#user enters first course name and score
course_name_1=input("course name: ")
score_1=int(input("score: "))
if score_1 < 0 or score_1 > 100:
     print("invalid score. score must strcitly be between 0 and 100")
else:
#GRADING SYSTEM
 if score_1 > 90:
    print("A")
 elif score_1 > 80:
    print("B")
 elif score_1 > 70:
    print("C")
 else:
    print("U")

#COURSE 2
#user enters first course name and score 
course_name_2=input("course name: ")
score_2=int(input("score: "))
if score_2 < 0 or score_2 > 100:
     print("invalid score. score must strcitly be between 0 and 100")
else:
#GRADING SYSTEM
 if score_2 > 90:
    print("A")
 elif score_2 > 80:
    print("B")
 elif score_2 > 70:
    print("C")
 else:
    print("U")

#COURSE 3
#user enters first course name and score
course_name_3=input("course name: ")
score_3=int(input("score: "))
if score_3 < 0 or score_3 > 100:
     print("invalid score. score must strcitly be between 0 and 100")
else:
#GRADING SYSTEM
 if score_3 > 90:
    print("A")
 elif score_3 > 80:
    print("B")
 elif score_3 > 70:
    print("C")
 else:
    print("U")

#CALCULATION
total=score_1 + score_2 + score_3
print("Your total score is:",total)
average=total/3
print("Your average is:",average)
if average > 60:
    print("You passed the semester")
else:
    print("You failed the semester")




