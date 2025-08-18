# Task 3: Simulate a football match ticket system
seat_numbers = set(range(1, 51)) # Store all seat numbers (1 to 50) in a set.

# Ask users to "book" a seat by entering the number.
booking1 = int(input("Enter your booking number: "))
booking2 = int(input("Enter your booking number: "))
booking3 = int(input("Enter your booking number: "))
booking4 = int(input("Enter your booking number: "))
booking5 = int(input("Enter your booking number: "))

# Remove booked seats from the set.
seat_numbers.remove(booking1)
seat_numbers.remove(booking2)
seat_numbers.remove(booking3)
seat_numbers.remove(booking4)
seat_numbers.remove(booking5)

# Show remaining seats after each booking.
print(seat_numbers)