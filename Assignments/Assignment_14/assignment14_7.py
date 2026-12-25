# write a program which accepts one number and return true is number is divisible by 5 
Divisibility = lambda No : True if No%5==0 else False 


def main() :
    No= int(input("ENter your number : "))

    Ret = Divisibility(No)

    if Ret==True :
        print("Number is divisible by 5 ")
    else :
        print("Number is Not divisible by 5 ")    

if __name__ == "__main__":
    main()