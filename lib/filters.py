# -----------------------------------------
# filters.py
# -----------------------------------------
# This file is responsible for FILTERING students.
# It does NOT print anything.
# It does NOT change data.
# It ONLY returns filtered results.
# -----------------------------------------

def filter_students_by_major(student_list, major):
    """
    This function returns a NEW list of students
    whose major matches the major provided.

    - student_list: a list of student tuples
    - major: the major we want to filter by (string)

    We use a LIST COMPREHENSION because:
    - It is clean
    - It is readable
    - It is efficient
    """

    return [
        student                         # keep the whole student tuple
        for student in student_list     # loop through each student
        if student[2].lower() == major.lower()
        # student[2] is the major
        # .lower() makes the comparison case-insensitive
    ]
