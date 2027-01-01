#Write a lambda function using filter() which accepts a list of numbers and returns a list 
#of odd number 

def main():
    Data = [1 ,2 ,3 , 4, 5,6, 7]

    Result = list(filter(lambda No : No%2==1 , Data ))

    print("Odd elements in list : ",Result)


if __name__ == "__main__":
    main()