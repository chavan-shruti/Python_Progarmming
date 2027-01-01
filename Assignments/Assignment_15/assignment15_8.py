#Write a lambda function using filter() which accepts a list of number and returns the list of numbers divible  by 3 and 5 both 

def main():
    Data = [ 1 ,2,3,4,15,6]

    Result = list(filter(lambda No : No%3==0 and No%5==0 , Data))

    print("list of numbers diivisible bby both 3 and 5 : ",Result)


if __name__ =="__main__":
    main()