#write a lambda function which accepts two number and return max  number 

CheckMax = lambda No1 , No2 : No1 if No1>No2 else No2

def main():
    No1= int(input("Enter 1st number : "))
    No2 = int(input("ENter 2nd number : "))

    Ret = CheckMax(No1 , No2)
    print("Max number from 2 is : ", Ret)

if __name__ == "__main__":
    main()