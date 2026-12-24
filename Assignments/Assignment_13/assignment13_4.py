#Write a program which accepts one number and print binary equivalent 

def Binary(Numb) :
    iDigit = 0 
    iBinary = 0
    iPlace = 1 

    while Numb != 0 :
        iDigit = Numb % 2 
        iBinary = iBinary + (iDigit * iPlace)

        Numb = Numb//2
        iPlace = iPlace*10 

    print("Binary is Equivalent to : " ,iBinary )
     
    


def main() :
    No = int (input("enter your number : "))

    Binary(No)


if __name__ =="__main__" :
    main()