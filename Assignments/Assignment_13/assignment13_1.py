#Write a ptogram which accepts length and width of rectangle and print area 

def RectangleArea(Num1 , Num2) :
    Area = Num1 * Num2 
    return Area 



def main() :
    No1 = int(input("enter length  : "))
    No2 = int (input("enter width :"))

    Ret = RectangleArea(No1 , No2)
    print("Ara of rectangle is : ",Ret )





if __name__ == "__main__":
    main()