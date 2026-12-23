#Write a program which accepts one number and check whether it is palindrome or not 
#121
# palindrome s

def CheckPalindrome(Numb) :
    Rev =0 
    temp=Numb

    while Numb>0 :
        i = Numb %10 
        Rev = (Rev*10) +i 
        Numb= Numb//10

    if temp==Rev :
      return True 

    return False 


def main() :
    No= int (input("enter your number : "))

    Bret =  CheckPalindrome(No)
    if Bret==True :
        print("given number is palindrome")
    else:
        print("given number is not Palindrome ")    



if __name__ == "__main__" :
    main()