"""This program performs simple ATM actions.
"""

# Set starting balance and an empty list to store transactions
balance = 10000
history = []

# Keep showing the menu until the user chooses Exit
while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check balance")
    print("4. Exit")
    
    # Ask the user to pick an option
    choice = input("Choose an option (1-4): ")

    # Option 1: Add money to the balance
    if choice == "1":
        amount = float(input("Enter deposit amount: "))
        balance = balance + amount
        history.append("Deposited: " + str(amount))  # Save record in history
        print("Deposit successful!")

    # Option 2: Take money out of the balance
    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))
        
        # Check if the user has enough money
        if amount > balance:
            print("Insufficient balance")
        else:
            balance = balance - amount
            history.append("Withdrew: " + str(amount))  # Save record in history
            print("Withdrawal successful!")

    # Option 3: Show the current balance
    elif choice == "3":
        print("Current balance:", balance)

    # Option 4: Show all past transactions and stop the program
    elif choice == "4":
        print("Transaction History:")
        for record in history:
            print("-", record)
        break  # Exit the while loop

    # Handle any wrong menu number or text
    else:
        print("Invalid choice")
