#Write a program which accepts one number and print sum of digits 
#123
#6
def SumDigit(Numb) :
    i = 0 
    Sum =0 

    while Numb >0 :
        i = Numb%10
        Sum = Sum + i 
        Numb = Numb//10

    return Sum


def main():
    No = int (input("ENter your number : "))

    Ret=SumDigit(No)
    print("Sum of digits of given number are : ",Ret)
    
if __name__ == "__main__" :
    main()