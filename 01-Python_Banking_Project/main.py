# Python_Banking_Program:

# fns:show_balance, deposit, withdraw.


def show_balance(balance):
    print("*************************************************")
    print(f"Your balance is: ${balance:.2f}") # for 2 placesof decimal, use format specifier: .2f
    print("*************************************************")


def get_amount(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("*************************************************")
            print("Please enter a valid number.")
            print("*************************************************")



def deposit():

    #local_variavle
    amount = get_amount("Enter an amount to be deposited: ")

    if amount <= 0:
        print("*************************************************")
        print("That is not a valid amount")
        print("*************************************************")
        return 0
    else:
        return amount




def withdraw(balance):
    #local_variable
    amount = get_amount("Enter an amount to be withdrawn: ")

    if amount > balance:
        print("*************************************************")
        print("Insufficient funds")
        print("*************************************************")
        return 0                       # note: return 0 indicate that the withdrawal was unsuccessful due to insufficient funds.
    elif amount <= 0:
        print("*************************************************")
        print("Amount must be greater than 0")
        print("*************************************************")
        return 0                       # note: return 0 indicate that the withdrawal was unsuccessful due to an invalid amount.
    else:
        return amount




def main():

    # Variables: balance, is_running, choice.
    balance = 0
    is_running = True


    # boolean so need to use == True    
    while is_running==True:
        print("*************************************************")
        print("Welcome to the Banking Program!")
        print("*************************************************")

        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        print("*************************************************")
        choice = input("Enter your choice (1-4): ")  # input data type is string.

        if choice == "1":
            show_balance(balance)

        elif choice == "2":
            balance += deposit()

        elif choice == "3":
            balance -= withdraw(balance)

        elif choice == "4":
            is_running = False

        else:
            print("*************************************************")
            print("That is not a valid choice")
            print("*************************************************")

    print("*************************************************")
    print("Thank you! Have a nice day!")
    print("*************************************************")


if __name__ == "__main__":
    main()