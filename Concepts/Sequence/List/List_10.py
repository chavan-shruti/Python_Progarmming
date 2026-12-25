
def Summation(Values) :

    Sum = 0 

    for x in Values  :                           # ek ek elment data madhun x madhe kadun milnar ahe 
        Sum = Sum + x 

    print("Summation is : " , Sum)     



def main() :

    Data = []

    Size = int (input("enter no of elemts : "))

    print("Enter the Elements : ")

    for i in range(Size) :
        No = int (input())
        Data.append(No)                     

    Summation(Data)


if __name__ == "__main__" :
   main() 