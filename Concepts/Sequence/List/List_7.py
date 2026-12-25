def main() :

    Data = []

    Size = int (input("enter no of elemts : "))

    print("Enter the Elements : ")
    for i in range(Size) :
        No = int (input())
        Data.append(No)                      # elements no madhun data list mahde gela 

    print("User entere data : ", Data)



if __name__ == "__main__" :
   main() 