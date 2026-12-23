#Write a program which accepts one number and print reverse of tha numbe r
# 123 
#321

def Reverse(Numb) :
    i=0
    Rev =0
   
    while Numb >0  :
        i = Numb%10 
        Rev = (Rev*10) + i
        Numb= Numb//10

    print("Reverse of given number is : ", Rev)   


def main() :
    No= int(input("Enter your number : "))

    Reverse(No)

if __name__ == "__main__" :
    main()