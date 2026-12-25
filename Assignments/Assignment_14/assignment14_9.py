#write a lambda function which accepts two numbers and returns Multiplication

Multiplication = lambda No1 , No2 : No1 * No2 

def main():
    No1= int(input("Enter 1st number : "))
    No2= int (input("Enter 2nd number : "))

    Ret = Multiplication(No1 , No2 )
    print(" Multiplication is : ",Ret)
     

if __name__ == "__main__":
    main()