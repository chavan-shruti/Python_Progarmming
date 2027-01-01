#Write a lambda function using filter() which accepts a list of number and returns the count of even number 

def main():
    Data = [ 1 ,2,3,4,5]

    result = len(list(filter(lambda No : No%2==0 , Data )))

    print("Count of even number : ", result)


if __name__ =="__main__":
    main()