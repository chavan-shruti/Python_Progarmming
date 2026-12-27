def main():

      Ans =0            #UnboundLocalError , karan As try block madhe ahe , ani shevtacha print Ans access karu shkt nhvt 
      try: 

        print("Enter 1st number : ")
        No1 = int (input())

        print("Enter 2nd number : ")
        No2 = int(input())

        Ans = No1/No2

      except ZeroDivisionError  :                           #jyani exception yenare tya class ch nav dya
          print("unable to divide by 0 ")
          
      print("Division is : ",Ans)  #bydefault float madhe ans yet


if __name__ == "__main__":
    main()


# exception occured when 0 or char is given as input 
#ZeroDivisionError: division by zero --- he Exception ahe 
#ValueError: invalid literal for int() with base 10: 'g'