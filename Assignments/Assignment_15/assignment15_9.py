#Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements 

from functools import reduce


def main():
    Data = [1 ,2,3 ]

    Result = reduce(lambda A , B : A*B , Data , 1)

    print("Product of alll elemts : ", Result)



if __name__ == "__main__":
    main()