#write a lambda function which accepts one number returns true if number is odd other wise false 
CheckOdd = lambda No : True if No%2==1 else False 

def main():
    No= int(input("Enter 1st number : "))

    Ret = CheckOdd(No )
    if Ret==False :
      print("Number is Even ")
    else :
       print("Number is Odd ")  

if __name__ == "__main__":
    main()