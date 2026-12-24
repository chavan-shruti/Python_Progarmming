#Write a program which accepts one number and check whether it is prefect number or not 

# 6  (1+2+3=6) , 28 (1+2 +4+7 +14 = 28)
# prefect number 

def PrefectNo(Numb) :
    count = 0 

    if Numb<0 :
        return False 

    for i in range (1 , Numb, 1) :
        if (Numb%i == 0 ) :
            count = count + i 

    return Numb==count 
        

 


def main() :
    No = int (input("enter your number : "))

    Ret =PrefectNo(No)

    if Ret==True :
        print("given number is prefect  number ")
    else :
        print("given number is not prefect number")    

if __name__ == "__main__":
    main()