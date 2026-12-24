#Write a program which accepts radius of circle and prints area of circle 

def CircleArea(Numb):
    Area = 3.14*Numb*Numb
    return Area


def main() :
    No = int (input("Enter Radius : "))

    Ret = CircleArea(No) 
    print("Area of circle is : ", Ret)

if __name__ == "__main__" :
    main()