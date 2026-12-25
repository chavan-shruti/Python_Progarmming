
def Summation(Values ) :                   # value is like Arr
    print("Values from Summation function " , Values) 

      
     


def main() :

    Data = []

    Size = int (input("enter no of elemts : "))

    print("Enter the Elements : ")
    for i in range(Size) :
        No = int (input())
        Data.append(No)                      # elements no madhun data list mahde gela 

    Summation(Data)    #Data list is passed as a paramter 



if __name__ == "__main__" :
   main() 