try:
    balance=float(input("Enter account Balance : "))
    withraw=float(input("Enter withrawel amount : "))

    if withraw<=0:
        raise ValueError("Withrawel amount must be greater  than 0.")
    if withraw > balance:
        raise Exception("Insufficiant balance.")
    
    balance=balance-withraw
    print("Withrawel successfull")
    print("Remaining Balance",balance)
except ValueError as e:
    print("Input error",e)
except Exception as e :
    print("transaction fail",e)

finally:
    print("Thankyou for visiting  DD Bank ATM")

