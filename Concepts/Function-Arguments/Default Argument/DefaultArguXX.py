
def Area(PI=3.14 ,Radius ) :      #iSSUE     #default argu should be at end function prototye
    Result = None ;    # data typde of result tharla nahi = none
    Result = PI * Radius * Radius
    return Result 




def main() :
    ans = Area(10.5 )
    print(ans)

    ans = Area( 3.14 , 10.5 )
    print(ans)

    ans= Area(PI=7.5 , Radius= 10.5 )
    print(ans)
        


if __name__ == "__main__" :
    main()



 #default argu should be at end function prototye

