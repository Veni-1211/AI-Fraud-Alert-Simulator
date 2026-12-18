print("AI FRAUD ALERT SIMULATOR")
print("Welcome to AI FRAUD ALERT SIMULATOR")
transaction_limit = 10000
while True:
    print("1. Check Transaction")
    print("2. Exit")
    choice = int(input("Enter Your Choice"))
    if choice == 1:
        customer_name = input("Enter customer name: ")
        amount = float(input("Enter transaction amount: "))
        location = input("Enter transaction location: ")
        suspicious = False
        print("--- TRANSACTION DETAILS ---")
        print("Customer:", customer_name)
        print("Amount: Rs.", amount)
        print("Location:", location)
        print("\n--- FRAUD DETECTION ---")
        if amount > transaction_limit:
            print("Warning: High transaction amount!")
            suspicious = True
        if location == "unknown":
            print("Warning: Unknown transaction location!")
            suspicious = True
        if amount <= 0:
            print("Warning: Invalid transaction amount!")
            suspicious = True
        print("--- FINAL RESULT ---")

        if suspicious == True:
            print("FRAUD ALERT!")
            print("Transaction requires further review.")
        else:
            print("TRANSACTION SAFE")
            print("No suspicious rule was triggered.")
    elif choice == 2:
        print("Thank you for using AI Fraud Alert!")
        break
    else:
        print("Invalid choice. Please try again.")
