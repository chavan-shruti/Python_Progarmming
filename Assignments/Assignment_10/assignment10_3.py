#write a program which accepys one number and proint factorial of that number 
#5 
#5 = 5 * 4 * 3 * 2 * 1 =  120

def Factorial(Numb) :
    i = Numb
    Fact = 1 
    while i>=1 :
        Fact = Fact * i  
        i= i-1 
        
    return Fact     



def main() :
    print("enter your number : ")
    No = int (input())

    Ret = Factorial(No)
    print("Factorial of the given numbr is : " , Ret )

if __name__ == "__main__" :
    main()