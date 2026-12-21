
def Area(Radius , PI) :
    Result = None ;    # data typde of result tharla nahi = none
    Result = PI * Radius * Radius
    return Result 




def main() :
    ans = Area(10.5 , 3.14)
    print(ans)

    ans = Area( PI=3.14 ,Radius= 10.5 )
    print(ans)
        


if __name__ == "__main__" :
    main()
      