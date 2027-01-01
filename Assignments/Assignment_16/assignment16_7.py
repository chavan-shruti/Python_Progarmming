#return true or flase , if number is divisiblity of 5 

def Check(No):
    if (No%5==0):
        return True 


    


def main():
    No = int (input("ENter your number : "))

    ret=  Check(No)

    if (ret):
        print("Number divisible by 5 ")
    else:
        print("Number is NOt divisible by 5")    


if __name__ == "__main__":
    main()