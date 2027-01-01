#Write a lambda function using filter() which accepts a list of string and returns the list of string having length greater then 5

def main():
    Data = ["Shruti" , "Aishu" , "Varun" , "Vaishali " , "Appa"]

    Result = list(filter(lambda str : len(str)<=5, Data ))

    print("String having less than 5 character : ", Result)


if __name__ == "__main__":
    main()