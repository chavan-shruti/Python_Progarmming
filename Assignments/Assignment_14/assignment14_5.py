#write a lambda function which accepts one number returns true if number is even other wise false 
CheckEven = lambda No : True if No%2==0 else False 

def main():
    No= int(input("Enter 1st number : "))

    Ret = CheckEven(No )
    if Ret==True :
      print("Number is Even ")
    else :
       print("Number is Odd ")  

if __name__ == "__main__":
    main()