def main() :

    Data = []

    Size = int (input("enter no of elemts : "))

    print("Enter the Elements : ")

    for i in range(Size) :
        No = int (input())
        Data.append(No)                     

    Sum = 0 

    for x in Data  :                           # ek ek elment data madhun x madhe kadun milnar ahe 
        Sum = Sum + x 

    print("Summation is : " , Sum)     



if __name__ == "__main__" :
   main() 