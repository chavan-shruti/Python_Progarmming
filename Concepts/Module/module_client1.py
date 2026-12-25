import Arithmatic

def main() : 
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : ")) 

    Sum = Arithmatic.Addition(Value1 , Value2) 
    print("Addition is : ", Sum)

    Diff = Arithmatic.Substraction(Value1 , Value2)
    print("Difference is : ", Diff)

if __name__ ==  "__main__" :      #starter 
    main()
   