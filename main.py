# global variable\
import sys
import time

pin = "1103"
transaction_history = []


def show_balance(balance):
  print(f"Your current balance is ${balance:.2f}")

def deposit():
  try:
    amount = float(input("Enter the amount to be deposit: "))

    if amount < 0:
      print("Deposit amount can not be less than 0")
      return 0
    elif amount % 100 != 0:
      print("Deposited amount must be multiple of 100")
      return 0
    else:
      print(f"${amount} desposited successfully")
      transaction_history.append(f"{len(transaction_history) + 1}. Deposited ${amount} at {time.ctime()}")
      return amount

  except ValueError:
    print("Invalid Input! Please enter an number")
    return 0
  
def withdraw(balance):
  try:
      amount = int(input("Enter the amount to be withdraw: "))

      if amount > balance:
        print("Insufficient funds!")
        return 0
      elif amount <= 0:
        print("Withdrawl amount can't be equal to zero or less than zero")
        return 0
      elif not amount % 500 == 0:
        print("Amount should be multiple of 500")
        return 0
      else:
        print(f"${amount} withdrawal successfully")
        transaction_history.append(f"{len(transaction_history) + 1}. Withdrawal ${amount} at {time.ctime()}")
        return amount
      
  except ValueError:
    print("Invalid Input! Enter a number here")
    return 0


def authentication(pin):
  attempts = 5
  while attempts > 0:
    entered_pin = input("Enter your four digit pin: ")
    if entered_pin == pin:
      print("You successfully logged in")
      return True
    else:
      attempts -= 1
      print(f"Invalid Pin! You have {attempts} left")
    
  print("Too many incorrect attempts. Exiting")
  sys.exit()

def change_pin():
  global pin
  attempts = 3

  while attempts > 0:

    old_pin = input("Enter your current pin: ")
    if old_pin != pin:
      attempts -= 1
      print("Incorrect Pin")
      print(f"You have {attempts} left")
      continue
    
    new_pin = input("Enter new pin! You would like to add: ")
    confirm_pin = input("Confirm your new pin: ")
    
    if new_pin == old_pin:
      print("You have already set that PIN! Try different PIN")
      continue

    elif new_pin == confirm_pin and len(new_pin) == 4 and new_pin.isdigit():
      pin = new_pin
      print("✅PIN Changed successfully") 
      return True
    else:
      print("❌Pin mismatch or Invalid format")
      attempts -= 1
      print(f"You have {attempts} left")


  print("No attempts left. Try again after sometime")
  sys.exit()

def mini_statement():
  print("-------------------------------------------")
  print("***MINI STATEMENT (LAST 5 TRANSACTION***")
  print("-------------------------------------------")
  if not transaction_history:
    print("No Transaction History yet.")
  else:
    for tx in transaction_history[-5:]:
      print(tx)

  print("----------------------------------------------")
  


def main():

  global pin

  if not authentication(pin):
    return
  
  balance = 0
  is_running = True

  while is_running:
    print("***************************************")
    print("BANKING PROGRAM")
    print("****************************************")
    print("1.Check Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Reset PIN")
    print("5.Mini-Statement")
    print("6.Exit")
    print("******************************************")

    choice = input("Enter your choice here: ")

    match choice:
      case "1":
        show_balance(balance)
      case "2":
        balance += deposit()
        show_balance(balance)
      case "3":
        balance -= withdraw(balance)
        show_balance(balance)
      case "4":
        change_pin()
      case "5":
        mini_statement()
      case "6":
        print("Thanks for your Visit!")
        is_running = False
      case _:
        print("Invalid Choice! Try Again")


    print("**HAPPY BANKING**")





if __name__ == "__main__":
  main()