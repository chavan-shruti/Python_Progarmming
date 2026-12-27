import schedule 
import datetime
import time

def Display():
    print("shruti_Aishu_Varun")

def main() :
    print("inside task schedular : ",datetime.datetime.now())

    schedule.every(5).seconds.do(Display) 

    while True :
        schedule.run_pending()
        time.sleep(2)
  
if __name__ == "__main__" :
    main()