
def Area( Radius= 10.5 , PI=3.14  ) :        
    Result = None ;                   
    Result = PI * Radius * Radius
    return Result 




def main() :
    ans = Area( )          #default param ghener (10.5 , 3.14)
    print(ans)
  
    ans = Area( 5.14)     # radius is positional and PI will be default (5.14 , 3.14)
    print(ans)

    ans= Area( 7.5 ,11 )    #  default params gets over written by  (7.5 , 11)
    print(ans)
        


if __name__ == "__main__" :
    main()



 #default argu should be at end function prototye

#if function has n argument then we can use default n argu