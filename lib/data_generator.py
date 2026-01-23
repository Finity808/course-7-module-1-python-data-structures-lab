# -----------------------------------------
# data_generator.py
# -----------------------------------------
# This file is responsible for GENERATORS.
# Generators are memory-efficient because
# they produce values one at a time instead
# of loading everything into memory.
# -----------------------------------------

def student_generator(student_list, major):
    """
    This function returns a GENERATOR EXPRESSION.

    It lazily produces students that match the given major.
    Nothing is loaded all at once.

    This is useful for LARGE datasets.
    """

    return (
        student                          # return the full student tuple
        for student in student_list      # loop through students
        if student[2].lower() == major.lower()
        # compare majors in a case-insensitive way
    )
