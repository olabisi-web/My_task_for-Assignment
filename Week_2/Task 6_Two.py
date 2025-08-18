# Unique names collector
# Collecting names of attendees
# Duplicates completely ignored
# Display name in alphaebetical order
print("Welcome to AI Developers Annual Seminar. Please enter your names appropriately.")  
attendees = set()
attendees.add(input("Enter your name: "))
attendees.add(input("Enter your name: "))
attendees.add(input("Enter your name: "))
attendees.add(input("Enter your name: ")) 
attendees.add(input("Enter your name: ")) 
attendees.add(input("Enter your name: "))
attendees.add(input("Enter your name: "))
attendees.add(input("Enter your name: "))
attendees.add(input("Enter your name: "))
attendees.add(input("Enter your name: "))

print("\nattendees:", attendees) # Duplicates completely ignored

# Display names in alphabetical order.
names = sorted(attendees) 
print(f"\nAI Developers Seminar Attendees.\n================================\n{names}")