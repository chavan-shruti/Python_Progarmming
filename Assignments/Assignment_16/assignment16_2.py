#Write a program which contains one function named as checkNum() which accepts one
#parameter as number . if number is even then it should display "Even number "

def CheckEven(No):
    if No%2==0:
     print("even number ")

    else :
       print("odd number ") 


def main():
    No = int(input("ENter your number :"))
    CheckEven(No)


if __name__ == "__main__":
    main()