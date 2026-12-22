#write a program which accepts one number and checks whether it is divisible by 3 and 5 

def Divisibility(Numb) :
    if((Numb%3==0) and (Numb%5==0)) :
        print(Numb,"is divisible by both 3 and 5 ")

    else :
        print("the given is not divible by either 3 and 5 , or by both  ")   
        


def main():
    print("Enter your Number : ")
    No=int(input())

    Divisibility(No)

if __name__ =="__main__" :
    main()