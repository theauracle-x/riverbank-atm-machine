# Create a simple ATM that allows users to check balances, withdraw and deposit money.
# Error handling challenges:
# - Attempting to withdraw more than the balance.
# - Entering negative amounts.
# - Entering non-numeric values.
# - Selecting an invalid transaction.

print("WELCOME TO RIVERBANK ATM")
print("Select an action to carry out:")

action = 0
account_bal = 250000
default_pin = 1234
while action != "5":
    print("1. Withdraw\n2. Deposit\n3. Inquiry\n4. Change pin\n5. Exit")
    action = input("What would you like to do today? ")
    try:
        if action == "1":
            #wamount is withdrawal.
            wamount = int(input("Enter amount to withdraw: "))
            if wamount > 0 and wamount < account_bal:
                pin = int(input("Enter transaction pin: "))
                if pin == default_pin:
                    account_bal = account_bal - wamount
                    print("Transaction Successful, Take your cash!")
                    print(f"Current account balance is ${account_bal}.")
                else:
                    print("Incorrect pin, transaction failed.")
                    quit()
            else:
                print("Error, Insufficient balance.")
                quit()
        elif action == "2":
            #damount is deposit amount.
            damount = int(input("Enter amount to deposit: "))
            if damount > 0:
                pin = int(input("Enter transaction pin: "))
                if pin == default_pin:
                    account_bal = account_bal + damount
                    print("Transaction Successful!")
                    print(f"Current account balance is ${account_bal}.")
                else:
                    print("Incorrect pin, transaction failed.")
                    quit()
        elif action == "3":
            pin = int(input("Enter transaction pin: "))
            if pin == default_pin:
                print(f"Your current balance is ${account_bal}.")
            else:
                print("Incorrect pin, transaction failed.")
        elif action == "4":
            pin = int(input("Enter old pin: "))
            if pin == default_pin:
                #npin is New pin.
                npin = int(input("Enter new pin: "))
                default_pin = npin
                print("Transaction pin successfully changed")
            else:
                print("Incorrect pin, transaction failed.")
        elif action == "5":
            print("Thank you for banking with us!")
            quit()
        else:
            print("Enter a valid action.")
    except:
        quit()

