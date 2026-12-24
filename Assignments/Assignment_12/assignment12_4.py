#write a program which accepts one number and print that many number starting from 1 
# 5
# 1 2 3 4 5

def Print(Num):
    for i in range(1 , Num+1 , 1 ):
        print(i)


def main():
    No = int(input("ENter your number : "))

    Print(No)


if __name__ == "__main__":
    main()