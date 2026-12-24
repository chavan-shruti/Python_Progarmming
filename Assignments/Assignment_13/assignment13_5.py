#Write a program which accepts marks and display :
# >=75 : Distinction 
# >=60 : First class
# >=50 :  Second class 
# <50 : Fail 


def DisplayCategory(Marks):
    if Marks<0 or Marks>100 :
        print("Invalid marks !")


    if (Marks >= 75 ):
        print("Passed with Distinction !")

    elif(Marks >= 65):
        print("Passed with First class !")


    elif(Marks >= 50 ):
        print("passed with Second Class ! ")

    else :
        print("opps ! Failed ")             



def main() :
    No = int (input("Enter Your Marks: "))

    DisplayCategory(No)



if __name__ == "__main__" :
    main()
