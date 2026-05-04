#NAME: OKURAME DAMIAN EFETOBORE
#MATRIC NUMBER: 250393
from input_module import get_Student_data
from Logic_module import calculate_grade
from Output_module import display_result
score_1, name_1 = get_Student_data()
display_result(name_1, score_1,calculate_grade(score_1))