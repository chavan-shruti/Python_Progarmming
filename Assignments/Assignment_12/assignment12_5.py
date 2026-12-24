#Write a program which accepts one  number and print that many number s in reverse order 
# 5 
# 5 4 3 2 1 

def Print(Num) :
    for i in range (Num , 0 , -1) :
        print(i)


def main() :
    No= int(input("ENter your number : "))

    Print(No)

if __name__ == "__main__" :
    main()