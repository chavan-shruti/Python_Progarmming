#Write a program which accepts one number and print count of digits in tht number 
# 7521  
#  4 


def CountDigit(Numb) :
    Count= 0 
    i = 0 

    while Numb>0 :
        i = Numb%10 
        Count= Count +1 
        Numb = Numb // 10

    return Count


def main() :
    No= int(input("Enter your number :  "))

    Ret = CountDigit(No)
    print("Digits in the given number are : ", Ret)
       


if __name__ == "__main__" :
    main()