#Write a 
#program which accepts one character and check whether it is vowel or Consonant

def CheckVowel(Alpha) :
    if (Alpha=='a' or Alpha=='e' or Alpha=='i' or Alpha=='u' or Alpha=='u' ):
        return True 

    else :
        return False 




def main() :
    Ch= input("Enter your Character : ")

    BRet = CheckVowel(Ch)

    if BRet==True :
        print("given character is Volew ")
    else :
        print("given character is Consonant ")    

if __name__ == "__main__" :
    main()