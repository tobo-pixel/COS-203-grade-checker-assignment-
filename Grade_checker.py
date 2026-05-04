#NAME: OKURAME DAMIAN EFETOBORE
#MATRIC NUMBER: 250393
def get_student_data():
    student_name = input("What is your name: ")
    student_score = int(input("What is your score: "))
    return student_score, student_name

def calculate_grade(score):
    if score >= 50:
        print("You passed")
        status = "Passed"
    else:
        print("You failed")
        status = "Failed"
    return status

def display_result(name, score, grade):
    print(f"{name}, your score is {score}. Hence you have {grade} the course.")

score_1, name_1 = get_student_data()
grade_result = calculate_grade(score_1)
display_result(name_1, score_1, grade_result)
