import MarvellousList 

def main() :

    Data = []
   

    Size = int (input("enter no of elemts : "))

    print("Enter the Elements : ")

    for i in range(Size) :
        No = int (input())
        Data.append(No)                     

    Result = MarvellousList.Summation(Data)
    print("Summation is : " , Result)  


if __name__ == "__main__" :
   main() 