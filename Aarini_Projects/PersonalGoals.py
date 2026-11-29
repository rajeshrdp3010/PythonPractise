# ================================
# PERSONAL GOALS DISPLAY
# ================================

# ---------- PART 1: import the keyword module ----------
import keyword
# One line. You need this for Part 7.


# ---------- PART 2: ask the three questions ----------
person_name = input("Enter your name: ")
goal_name = input("Enter one skill you want to get better at: ")
target_month = input("Enter the month you want to reach it by: ")


# ---------- PART 3: store the practice time ----------
daily_minutes = 30
# Store the number 30 in a variable called daily_minutes.
# Type it as 30, NOT as "30".



# ---------- PART 4: the heading ----------
print("\nMY PERSONAL GOAL PLAN\n")
# Print MY PERSONAL GOAL PLAN with one blank line above it and one below.
# Do it in a single print() using \n at the start and the end.


# ---------- PART 5: the four plan lines ----------
print("Name:", person_name)
print("Goal:", goal_name)
print("Target month:", target_month)
print("Daily practice:", daily_minutes, "minutes")
# Four print() statements, each with a label and a variable separated by a comma:
#   Name: ...
#   Goal: ...
#   Target month: ...
#   Daily practice: ... minutes      <- this one has THREE values


# ---------- PART 6: two lines that join up ----------
print("Status: Not started")
print("Reminder: -Practise every day!")
# Print "Status:" ending in a space, then "Not started" on the next print.
# Print "Reminder:" ending in " - ", then "Practise every day!" on the next print.
# Both pairs must appear on ONE line each in the output.


# ---------- PART 7: the sentence and the keywords ----------
print("In one sentence:")
print(person_name, "wants to get better at", goal_name, "by", target_month, "and will practise for", daily_minutes, "minutes each day.")
# Print "In one sentence:" then one print() that joins the name, the goal,
# the minutes and the month into a readable sentence.
# Then print Python's reserved word list using
print("Python's reserved words:")
print(keyword.kwlist)