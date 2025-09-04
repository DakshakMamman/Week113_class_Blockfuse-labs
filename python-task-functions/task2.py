# 📝 Task 2: Student Profile Creator
def create_student_profile(**details):
    """
    Create a student profile using a dictionary.
    
    Parameters:
    details: Keyword arguments representing student details 
             (e.g., name, age, grade, hobbies)
    
    Returns:
    A dictionary containing the student profile.
    
    Example:
        profile = create_student_profile(name="Ada", age=20, grade="A", hobbies=["Reading", "Coding"])
        profile["name"]  # returns "Ada"
    """
    return details
profile = create_student_profile(name="Ada", age=20, grade="A", hobbies=["Reading", "Coding"])

print(profile["name"])     



