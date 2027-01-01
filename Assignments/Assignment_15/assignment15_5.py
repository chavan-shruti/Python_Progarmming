#Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element

from functools import reduce 


def main():
    Data = [ 1,2,3,4,5,6 ,87]

    Result = reduce(lambda A,B :A if A>B else B , Data , 0 )

    print("Max element from the list i s: ", Result)


if __name__ == "__main__":
    main()