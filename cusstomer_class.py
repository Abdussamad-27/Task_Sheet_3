class customer:

    def check_customer(self, name):
        self.name = name
        list = ["rohit", "navin"]
        if self.name in list:
            print(self.name, " is a old customer")
            return False
        else:
            list.append(self.name)
            print("He is a new customer")
            return True

    def check_purchase_amount(self, purchase_amount):
        self.purchase_amount = purchase_amount
        if self.purchase_amount > 12000:
            print(self.name, " has purchased over 12000")
            return True
        else:
            print(self.name, " has not purchased over 12000")
            return False

    def final_bill(self, boolean, boolean1, purchase_amount):
        self.boolean = boolean
        self.boolean1 = boolean1
        self.purchase_amount = purchase_amount

        if (self.boolean == True and self.boolean1 == True):
            discount = self.purchase_amount * (25 / 100)
            final_bill = self.purchase_amount - discount

        elif (self.boolean == True and self.boolean1 == False):
            discount = self.purchase_amount * (5 / 100)
            final_bill = self.purchase_amount - discount

        else:
            final_bill = self.purchase_amount

        print(self.name, " has to pay ", final_bill)



p1 = customer()

name = input("Enter name:")
purchase_amount = float(input("enter purchase amount:"))

boolean = p1.check_customer(name)
boolean1 = p1.check_purchase_amount(purchase_amount)

p1.final_bill(boolean, boolean1, purchase_amount)