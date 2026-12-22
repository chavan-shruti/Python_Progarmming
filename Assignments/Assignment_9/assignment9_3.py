#Write a program which accepts one number and print cube of that number 

def Cube(Numb) :
    return Numb*Numb*Numb


def main() :
    print("Enter your number : ")
    No = int (input())

    Ret =Cube(No)
    print("Cube of given number is : " , Ret )


if __name__ == "__main__" :
    main()