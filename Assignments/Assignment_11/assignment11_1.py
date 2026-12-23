#Write a program which accepts one number and checks whether it is prime or not
#11
#prime (divisible by only 1 and itself )

def CheckPrime(Numb) :
    for i in range (2 , Numb , 1) :
        if(Numb%i==0) :
            return False 

    return True     
        


def main() :
    No = int(input("Enter your number : "))

    Ret = CheckPrime(No)
    if (Ret==True) :
        print("The given number is Prime ! ") 
    else :
        print("The given number is NOT prime ! ")    

if __name__ == "__main__" :
    main()



    #in python : for i in range( 2 , 5 , 1 ) , start  is 2 which is included in iteration but END (5) is EXCLUDED from iteration 
    #tf output:  2 3 4  .i.e Start included , END excluded  