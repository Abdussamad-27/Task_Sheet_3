try:
    product_amount=float(input("Enter product amount  : "))
    payment_amount=float(input("Enter  amount to pay  : "))

    # if  type(accept_amount) == str():
    #     raise ValueError("Amount shuold be in numbers.")
    if payment_amount<product_amount or payment_amount>product_amount:
        raise Exception("payable  amount must be equal to product amount.")

    if payment_amount<0:
        raise ValueError ("payable  amount not be -ve.")

    
    # if accept_amount>product_amount:
    #     print("you have entetred more amount than the actual payble amount ")

    if payment_amount==product_amount:
        print("You have paid the Amount.")
        
except ValueError as e:
    print("Input error",e)
except Exception as e :
    print("transaction fail",e)

finally:

    print("Thankyou for using our Ecommerce Website")

