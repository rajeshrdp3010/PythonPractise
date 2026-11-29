# ================================
# SCHOOL CLUB MEMBER BADGE
# ================================

# ---------- PART 1: member details ----------
member_name = input("Enter the member name: ")
club_name = input("Enter the club name: ")
# Ask for the member name and the club name with input().
# Save each answer in its own variable.

# ---------- PART 2: data types ----------
member_number = 8
points = 9.5
is_active = True
# Make member_number = 8, points = 9.5 and is_active = True.
# Print each one with its data type, using type().
print(member_number, type(member_number))
print(points, type(points))
print(is_active, type(is_active))

# ---------- PART 3: badge code ----------
badge_code = member_name[:3] + club_name[-1] + str(member_number)
print(badge_code)

# Join: the first 3 letters of the name,
#       the last letter of the club,
#       and the member number turned into text.
# Save it in badge_code and print it.

# ---------- PART 4: final badge ----------
print("===== CLUB BADGE =====")

print("Member: " + member_name)
print("Club: " + club_name)
print("Code: " + badge_code)
print("Points: " + str(points) + " | Active: " + str(is_active))
# YOUR CODE HERE
# Print four lines: Member, Club, Code and Points | Active.
# Join the words and the values with +.
