yr=(input("Enter YEAR in (yyyy) Format:"))
day=1
yr=int(yr)
#mon=int(mon)
def check_year(yr):
    yr=yr-1
    a=yr//100
    b=a%4
    odd=0
    if(b==0):
        odd=0
    elif(b==1):
        odd=5
    elif(b==2):
        odd=3 
    elif(b==3):
        odd=1
    c=yr%100
    d=c//4
    e=c-d
    f=((d*2)+(e))%7 
    odd=odd+f
    return odd
def print_day(): 
    a=0;b=0
    a=check_year(yr)
    b=1
    odd=(a+b)%7
    return odd  
mon=["JANUARY","FEBRUARY","MARCH","APRIL","MAY","JUNE","JULY","AUGUST","SEPTEMBER","OCTOBER","NOVEMBER","DECEMBER"]
if yr%4==0:
    date=[31,29,31,30,31,30,31,31,30,31,30,31]
else:
    date=[31,28,31,30,31,30,31,31,30,31,30,31]    
i=0
c=1
odd=print_day()
n=-1
print("    CALENDAR OF YEAR "+str(yr))
while(i<12):
    if(i==0):
        print()
    else:
        print()
        print()    
    print("          "+mon[i])
    i=i+1
    val=1
    if(i==1):
        di=odd
        d=di
    else:
        d=di
    n=n+1    
    print("Sun  Mon  Tue  Wed  Thu  Fri  Sat")
    while(True):
        if c>date[n]:
            c=1
            break  
        if val==1:
            print(' '*(di*5),sep='',end='')
            val=0
        else:
            if d%7==0:
                if d==0:
                    pass
                else:
                    print()
            if c<10:
                print(c,sep='',end='    ')
                d=d+1
            else:
                 print(c,sep='',end='   ')    
                 d=d+1
            c=c+1
            di=d%7
    
