def main():

      Ans =0           
      
      try: 

        print("Enter 1st number : ")
        No1 = int (input())

        print("Enter 2nd number : ")
        No2 = int(input())

        Ans = No1/No2

      except ZeroDivisionError  :                          
          print("unable to divide by 0 ")

      except ValueError :
          print("Unable to divide by non integer ")    
          
     
      else :
           print("Division is : ",Ans)  

      finally :                                    #used to relase resource 
          print("inside finally block ")     



if __name__ == "__main__":
    main()


# exception occured when 0 or char is given as input 
#ZeroDivisionError: division by zero --- he Exception ahe 
#ValueError: invalid literal for int() with base 10: 'g'



# 