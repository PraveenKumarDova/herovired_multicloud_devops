
def atm_withdrawal(withdrawal_amount):
    current_balance = 5000

    # Validation 1: Amount must be greater than 0

    if withdrawal_amount <= 0:
        print("Error: Withdrawal amount must be greater than 0")
        return False
    
    # Validation 2: Amount must be multiple of 500

    if withdrawal_amount % 500 != 0:
        print("Error: Withdrawal amount must be multiple of 500")
        return False
    
    # Validation 3: Sufficient balance

    if withdrawal_amount > current_balance:
        print(f"Error: Insufficient balance. Available: {current_balance}")
        return False
    
    # If all validations pass
    remaining_balance = current_balance - withdrawal_amount
    print(f"Withdrawal successful. Amount: {withdrawal_amount}")
    print(f"Reamining balance: {remaining_balance}")
    return True

# Take input from user

try:
    amount = int(input("Enter withdrawal amount: "))
    result = atm_withdrawal(amount)
    print("Return:", result)
except ValueError:
    print("Error: Please enter a valid integer amount")

    