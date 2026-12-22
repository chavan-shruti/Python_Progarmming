#write a program which accepts one number and print square  of that number 

def Sqaure(Numb) :
    return Numb*Numb 


def main() :
    print("ENter your number : ")
    No = int(input())

    Ret = Sqaure(No)
    print("Sqaure of given number is : " , Ret)

if __name__ == "__main__" :
    main()