# -----------------------------------------
# set_operations.py
# -----------------------------------------
# This file is responsible for SET-based logic.
# Sets are used when we want UNIQUE values only.
# -----------------------------------------

def unique_majors(student_list):
    """
    This function returns a SET of unique majors.

    Why a set?
    - Sets automatically remove duplicates
    - Order does not matter

    We use a SET COMPREHENSION for clarity and speed.
    """

    return {
        student[2]           # student[2] is the major
        for student in student_list
    }
