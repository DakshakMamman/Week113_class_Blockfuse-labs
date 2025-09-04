exams_score = [30,40,45,50,20,60]
result = map(lambda exam_score: exam_score + 10, exams_score)
print(list(result))



exams_score = [30,40,45,50,20,60]
def add_mark(score):
    return score + 10
result = map(add_mark, exams_score)
print(list(result))