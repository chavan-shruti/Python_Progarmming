#Accept number from user and display that number of * on screen 

def Display(No):

    for i in range (1,No+1 , 1):
        print("*")


def main():
    No = int(input("ENter your number : "))

    Display(No)

if __name__ =="__main__":
    main()