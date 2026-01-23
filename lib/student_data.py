# -----------------------------------------
# student_data.py
# -----------------------------------------
# This file is ONLY responsible for holding student data.
# No logic. No processing. Just raw data.
# Think of this as our "database".
# -----------------------------------------

# Each student is stored as a TUPLE.
# A tuple is used because:
# - The data should not change accidentally
# - The order always stays the same
#
# The structure of each student tuple is:
# (student_id, student_name, student_major)

students = [
    (101, "Alice Johnson", "Computer Science"),
    (102, "Bob Smith", "Mathematics"),
    (103, "Charlie Davis", "Physics"),
    (104, "David Wilson", "Computer Science"),
    (105, "Eve Lewis", "Mathematics"),
]
