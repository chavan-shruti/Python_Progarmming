#Accept one number and check whether the number is positive or not 

def Check(No):
    if (No<0):
        return False 
    else:
        return True 

    


def main():
    No = int (input("ENter your number : "))

    ret=  Check(No)

    if (ret):
        print("Number is positive")
    else:
        print("Number is negative ")    


if __name__ == "__main__":
    main()