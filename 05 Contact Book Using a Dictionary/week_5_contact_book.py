# Initialize empty dictionary for storing contacts
contacts = {}
# Main Contact Book Program Loop
while True:
    print("\n" + "="*30)
    print("      CONTACT BOOK MENU      ")
    print("="*30)
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Exit")
    print("="*30)
    
    choice = input("Enter your choice (1-3): ").strip()

    # Option 1: Add Contact
    if choice == "1":
        name = input("Enter Contact Name: ").strip().title()
        phone = input("Enter Phone Number: ").strip()
        email = input("Enter Email Address: ").strip()

        # Check if any input is empty
        if not name or not phone or not email:
            print("\n[ERROR] All fields (Name, Phone, Email) are required!")
        else:
            # Store in nested dictionary structure
            contacts[name] = {
                "phone": phone,
                "email": email
            }
            print(f"\n[SUCCESS] Contact for '{name}' added/updated successfully!")

    # Option 2: Search Contact
    elif choice == "2":
        search_name = input("Enter Contact Name to Search: ").strip().title()

        if not search_name:
            print("\n[ERROR] Name cannot be empty!")
        elif search_name in contacts:
            print(f"\n--- Contact Details for '{search_name}' ---")
            print(f"Phone Number : {contacts[search_name]['phone']}")
            print(f"Email Address: {contacts[search_name]['email']}")
        else:
            print(f"\n[NOT FOUND] No contact found with the name '{search_name}'.")

    # Option 3: Exit Program
    elif choice == "3":
        print("\nThank you for using Contact Book. Goodbye!")
        break

    # Invalid menu selection
    else:
        print("\n[INVALID CHOICE] Please enter a valid option (1, 2, or 3).")