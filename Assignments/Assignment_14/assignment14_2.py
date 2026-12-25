#write a lambda function which accepts one number and return cube of that number 

Cube = lambda No : No*No*No 

def main():
    No = int (input("Enter your number : "))

    Ret = Cube(No)
    print("cube of given number is : ", Ret )

if __name__ == "__main__":
    main()