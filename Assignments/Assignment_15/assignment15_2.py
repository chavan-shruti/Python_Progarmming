#Write a lambda function using filter() which accepts a list of number 
#and returns a list of even number 


def main():
    Data = [1,2,3,4,5]

    Result= list(filter(lambda No: No%2==0 , Data))
    print("List of Even Number : ",Result)

if __name__ =="__main__":
    main()