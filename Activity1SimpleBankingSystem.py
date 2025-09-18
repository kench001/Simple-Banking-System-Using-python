def banking_system():
    print("Welcome to banking system")
    balance = 0.0

    while True:
        print("*************************************")
        print("*     Choose your actions           *")
        print("*     1. Check your balance         *")
        print("*     2. Deposit                    *")
        print("*     3. Withdraw                   *")
        print("*     4. Exit                       *")
        print("*************************************")

        action = int(input("Enter your actions: "))
        if action == 1:
            print("Your balance is:", balance)
        elif action == 2:
            amount = float(input("Enter your amount: "))
            if amount > 0:
                balance = balance + amount
                print("Your balance is:", balance)
            else:
                print("Please enter a positive number")
        elif action == 3:
            amount = float(input("Enter your amount: "))
            if amount > balance:
                print("Your balance is insufficient")
            elif amount <= 0:
                print("Please enter a positive number")
            else:
                balance = balance - amount
                print("Your balance is:", balance)
        elif action == 4:
            print("Thank you customer!")
            break
        else:
            print("Enter valid actions between 1-4")

banking_system()