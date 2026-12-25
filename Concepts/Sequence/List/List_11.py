
def  Summation(Values) :

    Sum = 0 

    for x in Values  :                           # ek ek elment data madhun x madhe kadun milnar ahe 
        Sum = Sum + x 
   
    return Sum 


def main() :

    Data = []
    Result = 0 

    Size = int (input("enter no of elemts : "))

    print("Enter the Elements : ")

    for i in range(Size) :
        No = int (input())
        Data.append(No)                     

    Result = Summation(Data)
    print("Summation is : " , Result)  


if __name__ == "__main__" :
   main() 