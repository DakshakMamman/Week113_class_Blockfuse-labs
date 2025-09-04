'''
def  calculate_age(year_of_birth):
    cureent_year = 2025
    return currrent_year - year_of_birth


def bio(name, year, gender):
    return {
        "name": name
        "age": calculate_age(year)
    }

print(bio("Mimi", 1990, "M  "))
'''
'''
def greet(*names):
    list_names = {}
    key = 1
    for name in names:
        list_names[key] = name
        key +=1
    return list_names
print(greet("Tom"))

#args
def greet(*names):
  for name in names:
    print(f"Hello  {name}")
greet("Tom", "Jerry", "Mimi")

#kwargs
def student_bio(**details):
    for key,value in details.items():
        print(f"{key}: {vlaue}")
student_bio(name = "Mimi", age= 10, level=100)
student_bio(name = "Mimi", age= 10, level=100, gender = "Male")




def add_numbers(numbers):
    sum_number = 0
    for num in numbers:
         sum_number += num
    return sum_number
print(add_numbers([1,2,3]))
'''
def calculate_fact(number):
    #base case
    if number == 1 or number == 0:
        return 1
    else:
        #Recursive case
        return number * calculate_fact(number-1)
print(calculate_fact(5))


def fibbo(number):
    if number == 1:
        return 1
    elif number <= 0:
        return 0
    else:
        return fibbo(number-1) + fibbo(number-2)
print(fibbo(10))