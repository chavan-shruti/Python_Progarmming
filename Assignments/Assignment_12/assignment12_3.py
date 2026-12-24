#Write a program which accpets two number and print addition , substraction , multiplication , dividisn

Addition = lambda Numb1 , Numb2 : Numb1 + Numb2
Substraction = lambda Numb1 , Numb2 : Numb1 - Numb2
Multiplication = lambda Numb1 , Numb2 : Numb1 * Numb2
Division = lambda Numb1 , Numb2 : Numb1 // Numb2        



def main() :
    No1 = int(input("ENter your first number : "))
    No2= int(input("Enter your second number : "))

    Ret = Addition(No1 , No2) 
    print("Addition is : ", Ret)

    Ret =Substraction(No1 , No2)
    print("Substraction is : ", Ret)

    Ret = Multiplication(No1 ,No2) 
    print("Multiplication is : ", Ret)


    Ret =Division(No1 , No2)
    print("Divsion is : ",Ret)

if __name__ =="__main__" :
    main()


    # / = return float number = 6.2
    # // = return nearest whole number = 6