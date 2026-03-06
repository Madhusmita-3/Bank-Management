from datetime import datetime

class SBIBank:
    bank_name = "🏦 State Bank of India"
    branch = "BBSR"
    ifsc_code = "SBIN0000123"
    account_counter = 100244
    
    def __init__(self, name, email, aadhar, pan, mobile, acc_type, deposit, pin):
        SBIBank.account_counter += 1
        self.account_number = SBIBank.account_counter

        self.name = name
        self.email = email
        self.aadhar = aadhar
        self.pan = pan
        self.mobile = mobile
        self.acc_type = acc_type
        self.status = "Active"
        self.created_on = datetime.now().strftime("%d-%m-%Y")

        self.__balance = deposit
        self.__pin = pin
        self.__wrong_attempts = 0
        self.__pin_set = True

        self.transactions = []
        self.transactions.append(
            ("Deposit", deposit, self.created_on, "Account Opening")
        )

    # ---------- verify in pin ----------
    def __verify_pin(self, pin):
        if self.status == "Locked":
            print("Account is LOCKED. Contact SBI Branch.")
            return False

        if self.__pin == pin:
            self.__wrong_attempts = 0
            return True
        else:
            self.__wrong_attempts += 1
            print("Incorrect PIN")

            if self.__wrong_attempts >= 3:
                self.status = "Locked"
                print("Account LOCKED due to 3 wrong PIN attempts!")
            return False

   
    @staticmethod
    def pin_required(method):
        def wrapper(self, *args, **kwargs):
            try:
                upin = int(input("Enter PIN: "))
            except ValueError:
                print("PIN must be numeric.")
                return

            if self.__verify_pin(upin):
                return method(self, *args, **kwargs)
        return wrapper

    
    def show_account_creation(self):
        print("\n" + "-" * 40)
        print(self.bank_name)
        print("-" * 40)
        print("Account Created Successfully✅!")
        print("Account Holder :", self.name)
        print("Email          :", self.email)
        print("Aadhaar        : xxxx-xxxx-" + self.aadhar[-4:])
        print("PAN            :", self.pan)
        print("Mobile         :", self.mobile)
        print("Account Type   :", self.acc_type)
        print("Initial Deposit: ₹", self.__balance)
        print("Account Number :", self.account_number)
        print("Branch         :", self.branch)
        print("IFSC Code      :", self.ifsc_code)
        print("Status         :", self.status)
        print("Created On     :", self.created_on)
        print("-" * 40)

   
    @pin_required
    def deposit(self, amount):
        self.__balance += amount
        date = datetime.now().strftime("%d-%m-%Y")
        self.transactions.append(("Deposit", amount, date, ""))
        print("Deposit Successful!")
        print("Updated Balance:", self.__balance)

   
    @pin_required
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            date = datetime.now().strftime("%d-%m-%Y")
            self.transactions.append(("Withdraw", amount, date, ""))
            print("Withdrawal Successful!")
            print("Remaining Balance:", self.__balance)
        else:
            print("Insufficient Balance!")

   
    @pin_required
    def show_balance(self):
        print("\nAccount Number :", self.account_number)
        print("Account Holder :", self.name)
        print("Account Status :", self.status)
        print("Current Balance:", self.__balance)

    
    def change_pin(self):
        try:
            old_pin = int(input("Enter Current PIN: "))
        except ValueError:
            print("PIN must be numeric.")
            return

        if not self.__verify_pin(old_pin):
            return

        new_pin = int(input("Enter New PIN: "))
        confirm_pin = int(input("Confirm New PIN: "))

        if new_pin != confirm_pin or len(str(new_pin)) != 4:
            print("PIN mismatch or invalid PIN.")
            return

        self.__pin = new_pin
        self.__wrong_attempts = 0
        print("PIN changed successfully!")

   
    @pin_required
    def transaction_history(self):
        print("\nTransaction History:")
        for i, t in enumerate(self.transactions, 1):
            print(f"{i}. {t[0]} ₹{t[1]} | {t[2]} {t[3]}")


accounts = {}
current_user = None

print("\nWelcome to State Bank of India 🏦")

while True:

   
    if current_user is None:
        print("\n1. Create Account")
        print("2. Login")
        print("3. Close Account")

        choice = input("Enter choice: ")

        if choice == "1":
            acc = SBIBank(
                input("Name: "),
                input("Email: "),
                input("Aadhaar: "),
                input("PAN: ").upper(),
                input("Mobile: "),
                input("Account Type (Savings/Current): "),
                int(input("Initial Deposit: ")),
                int(input("Set 4-digit PIN: "))
            )
            accounts[acc.account_number] = acc
            acc.show_account_creation()

        elif choice == "2":
            acc_no = int(input("Account Number: "))
            pin = int(input("PIN: "))

            if acc_no in accounts and accounts[acc_no]._SBIBank__verify_pin(pin):
                current_user = accounts[acc_no]
                print("\n Login Successful")
                print("Welcome,", current_user.name)
            else:
                print(" Invalid Account Number or PIN")

        elif choice == "3":
            print("Thank you for using SBI 🏦")
            break

        else:
            print(" Invalid choice")

   
    else:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Change PIN")
        print("6. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            current_user.deposit(int(input("Amount: ")))

        elif choice == "2":
            current_user.withdraw(int(input("Amount: ")))

        elif choice == "3":
            current_user.show_balance()

        elif choice == "4":
            current_user.transaction_history()

        elif choice == "5":
            current_user.change_pin()

        elif choice == "6":
            print(" Logged out successfully")
            current_user = None

        else:
            print(" Invalid choice")
