#write a program which accepts one number and print all odd number till that number
# 10 
# 1 3 5 7 9 

def OddNumb(Numb) :
    i= 1 
    while i <=Numb :
        if(i%2==1) :
            print(i)
        i=i + 1 



def main() :
    No= int(input("Enter Your Number : "))

    OddNumb(No)




if __name__ == "__main__" :
    main()