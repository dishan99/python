print('Welcome to ATM')
Trials=3
UserPin= 1234

while Trials !=0:
    Pin=int(input('Please enter your four digit Pin number'))
    if Pin != UserPin:
       Trials-=1
       print('Wrong pin number,You Have',Trials,"Trials Left")
    else:
        UserChoice= input("d:Deposit or w: Withdraw")
        if UserChoice == "d":
            UserDeposit = input('Enter the amount you would like to deposit')
            print(UserDeposit,"$ have been deposited into your account")

        if UserChoice == "w":
            UserWithdrawn = input('Enter the amount you would like to withdraw')
            print(UserWithdrawn,"$ have been withdrawn from your account") 

    UserExit=input("Would you like to continue? Y/N : ")
    if UserExit=="N":
        print('Thank you for using atm')
        break
    else:
        continue              