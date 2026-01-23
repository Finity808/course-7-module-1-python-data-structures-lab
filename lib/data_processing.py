# -----------------------------------------
# data_processing.py
# -----------------------------------------
# This file is responsible for DISPLAYING student data.
# It turns raw tuples into readable text.
# -----------------------------------------

def format_student_data(student):
    """
    This function takes ONE student tuple and
    returns a nicely formatted string.

    Example output:
    "ID: 101 | Name: Alice Johnson | Major: Computer Science"

    We RETURN the string instead of printing it
    so other functions can reuse it.
    """

    # student[0] = student ID
    # student[1] = student name
    # student[2] = student major

    return f"ID: {student[0]} | Name: {student[1]} | Major: {student[2]}"


def display_students(student_list):
    """
    This function takes a LIST of students and
    prints each student in a readable format.

    It uses format_student_data() so we don't
    duplicate formatting logic.
    """

    # Loop through each student in the list
    for student in student_list:
        # Format the student and print it
        print(format_student_data(student))
