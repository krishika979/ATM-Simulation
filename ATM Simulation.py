accounts = {
    "1001": {"name": "", "pin": "1234", "balance": 5000},
    "1002": {"name": "Priya", "pin": "5678", "balance": 8000},
}
 
def login():
    print("\n----- ATM LOGIN -----")
    acc = input("Account No : ")
    pin = input("PIN        : ")
    if acc in accounts and accounts[acc]["pin"] == pin:
        print(f"✅ Welcome, {accounts[acc]['name']}!")
        return acc
    print("❌ Invalid credentials!")
    return None
 
def show_menu():
    print("\n----- MENU -----")
    print("1. Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
 
def run_atm(acc):
    while True:
        show_menu()
        ch = input("Choice : ")
 
        if ch == "1":
            print(f"$ Balance : ₹{accounts[acc]['balance']}")
 
        elif ch == "2":
            amt = int(input("Deposit ₹ : "))
            accounts[acc]["balance"] += amt
            print(f"✅ ₹{amt} added! New Balance : ₹{accounts[acc]['balance']}")
 
        elif ch == "3":
            amt = int(input("Withdraw ₹ : "))
            if amt > accounts[acc]["balance"]:
                print("❌ Low balance!")
            else:
                accounts[acc]["balance"] -= amt
                print(f"✅ ₹{amt} withdrawn! Balance : ₹{accounts[acc]['balance']}")
 
        elif ch == "4":
            print("👋 Thank you! Goodbye!")
            break
 
        else:
            print("❌ Invalid choice!")
 
# --- START ---
acc = login()
if acc:
    run_atm(acc)
 