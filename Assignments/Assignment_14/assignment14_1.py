#write a lambda function which accepts one number and return square of that number 

Square = lambda Numb : Numb*Numb 
 

def main():
    No = int (input("ENter your number :"))

    Ret = Square(No)
    print("square of given number is : ",Ret)


if __name__ == "__main__" :
    main()