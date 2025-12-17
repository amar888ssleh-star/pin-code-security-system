try:
    code_secret = 1234
    count = 0
    pin_code = int(input("enter your pin code :  "))
    while pin_code != code_secret:
        count += 1
        if count == 3:
            print("pin code is locked")
            break
        print("please enter your pin code again")
        pin_code = int(input("enter your pin code :  "))


    else:
        print("your pin code is correct")
        print("your balance is 1500")

except ValueError:
    print("please enter integer numbers only")























