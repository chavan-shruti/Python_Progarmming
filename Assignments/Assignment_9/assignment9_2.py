#write a program which contains one function CheckGreater() 
# that accepts two number and print the greater number 

def CheckGreater(Numb1 , Numb2 ) :
      if (Numb1>Numb2) :
           print(Numb1 ,"is greater ")

      else :
           print(Numb2, "is greater")
           

def main() :
     print("Enter your 1st Number :  ")
     No1= int(input()) 

     print("Enter your 2nd number : ")
     No2= int(input())
  
     CheckGreater(No1 , No2)

if __name__ == "__main__" :
    main() 

