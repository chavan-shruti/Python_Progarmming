#write a lambda function which accepts 3 number and return max  number 

CheckMax = lambda No1 , No2 ,No3: No1 if No1>No2 and No1>No3  else( No2 if No2>No1 and No2>No3 else No3)

def main():
    No1= int(input("Enter 1st number : "))
    No2 = int(input("ENter 2nd number : "))
    No3 = int (input("Enter 3rd number : "))

    Ret = CheckMax(No1 , No2, No3)
    print("Max number from 3 is : ", Ret)

if __name__ == "__main__":
    main()