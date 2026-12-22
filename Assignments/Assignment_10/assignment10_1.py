#write aprogram which acceopts one number from user and print its multiplication table of that number 
# 4 
# 4 8 12 16 20 24 28 32 36 40

def Multiplication(Numb) :
    print("Multiplication table for given number  is : ")
    for i in range(1 , 11 , 1) :
        print(Numb*i)


def main() :
    No= int (input("enter your number : "))

    Multiplication(No)


if __name__ == "__main__" :
    main()