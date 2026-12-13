def Addition(No1 , No2) :
    Result = 0                          # 0 lihlya mul result cha data type kalala 
    Result = No1 + No2 
    return Result 

def Substraction (No1 , No2) :
    Result = 0                          # 0 lihlya mul result cha data type kalala 
    Result = No1 - No2 
    return Result 


def main() : 
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : ")) 

    Sum = Addition(Value1 , Value2) 
    print("Addition is : ", Sum)

    Diff = Substraction(Value1 , Value2)
    print("Difference is : ", Diff)

if __name__ ==  "__main__" :      #starter 
    main()
   