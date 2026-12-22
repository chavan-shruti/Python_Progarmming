#write a program which accepts one number and print all even numbers till that number 
#10 
#2 4 6 8 10 

def EvenNum(Numb) :
    i = 1 
    while(i <= Numb ) :
        if(i%2==0) :
            print(i)
        i=i+1     


def main() :
    No = int(input("Enter your number : ")) 

    EvenNum(No)

if __name__ == "__main__" :
    main() 