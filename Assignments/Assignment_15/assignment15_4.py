#Write a lambda function using reduce() which accepts a list of number
# and returns the addition of all elements 

from functools import reduce


def main():
    Data = [ 1, 2,3 ]

    Result = reduce(lambda A,B : A+B , Data , 0  )

    print("Addition of elemnts in list by using reduce : ",Result)


if __name__ == "__main__":
    main()