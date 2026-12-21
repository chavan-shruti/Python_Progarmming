#write a function that does not return anything but prints a message
#explain the default return value of such a function 

def Display() :
    print("Thank You Marvellous ! ")

def main():
   result = Display()
   print(result)
   print(type(result))


if __name__ =="__main__" :
    main() 


    # default return value a function is the thing which we write in print 
    #for now it returns the string 