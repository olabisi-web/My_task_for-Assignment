# Task 4: Create a Unique Voters Registration System
print("\nList of Selected Voters.")
voter_1 = input("Name: ")
voter_2 = input("Name: ")
voter_3 = input("Name: ")
voter_4 = input("Name: ")
voter_5 = input("Name: ")

# voters = (voter_1, voter_2, voter_3, voter_4, voter_5)
voters = set() # Storing voters in a set 
for voter in [voter_1, voter_2, voter_3, voter_4, voter_5]:
    if voter in voters: 
        print(f"warning: {voter} has already registered.") # Display a warning, if a voter tries to register twice.
    else: 
        voters.add(voter)

print("\nTotal number of unique voters: ", len(voters)) # Display the total number of unique voters.
print("Voters list:", ", ".join(voters))