#write a program which accepts one number and print sum of first N natural number 
#5 
#15 


def SumNatural(Numb) :
    i=1
    Sum=0
    while i<= Numb  :
        Sum = Sum + i  
        i= i+1

    return Sum  

def main() :
    No = int (input("ENter your number : "))
    Ret = 0 

    Ret = SumNatural(No)
    print("Summation of first N natural number is : " , Ret )


if __name__ == "__main__" :
    main()


    # return sum inside the while loop ,
    # This means your function will return after the first iteration itself, instead of completing all iterations.

    # tf return must be at indentation of while (mhnje ch loop chya  baher )