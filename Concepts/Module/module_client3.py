from Arithmatic import Addition , Substraction

def main() : 
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : ")) 

    Sum = Addition(Value1 , Value2) 
    print("Addition is : ", Sum)

    Diff = Substraction(Value1 , Value2)
    print("Difference is : ", Diff)

if __name__ ==  "__main__" :      #starter 
    main()


   #Ar is alis of Arithmatic 