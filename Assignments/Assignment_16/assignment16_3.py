#Write a program which contains one function named as Add() which accepts two number from user and return addition 

def Add(Num1 , Num2):
   return Num1+ Num2
    


def main():
    No1 = int(input("Enter your 1st number :"))
    No2 = int (input("Enter your 2md number : "))

    Ret =Add(No1 , No2)
    print("Addition of given number is : ", Ret)


if __name__ == "__main__":
    main()