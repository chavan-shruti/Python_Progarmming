#write a program which accepts one number and print its factors 
# 12 
# 1 2 3 4 6 12

def Factors(Numb) :
    print("Factors of given number are : ") 
    for i in range(1 , Numb+1 , 1) :
        if(Numb%i==0):
          print(i)          


def main() :
    No= int(input("Enter your number : "))

    Factors(No)

if __name__ == "__main__" :
    main()