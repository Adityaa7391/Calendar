day,mon,yr=(input("Enter Date Month And Year In(dd/mm/yyy) Format:")).split()
day=int(day)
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
   # print(odd)
    c=yr%100
    d=c//4
    #print(d)
    e=c-d
   # print(e)
    f=((d*2)+(e))%7 
    #print(f)
    odd=odd+f
    return odd
def check_month(mon):
    count=0
    tot2=0
    total=0
    c=0
    if(mon=="01" or mon=="January"):
        count=0     
    elif(mon=="02" or mon=="February"):
        count=31
    elif(mon=="03" or mon=="March"):
        count=59     
    elif(mon=="04" or mon=="April"):
        count=90
    elif(mon=="05" or mon=="May"):
        count=120
    elif(mon=="06" or mon=="June"):
        count=151
    elif(mon=="07" or mon=="July"):
        count=181
    elif(mon=="08" or mon=="August"):
        count=212    
    elif(mon=="09" or mon=="September"):
        count=243
    elif(mon=="10" or mon=="October"):
        count=273
    elif(mon=="11" or mon=="November"):
        count=304
    elif(mon=="12" or mon=="December"):
        count=334
    c=yr
    #print(count)
    if(c%4==0):
        if(count==0 or count==31):
            total=count+day    
        else:
            total=count+day+1   
    else:
        total=count+day
   # print(total)
    tot2=total%7
    return tot2
def print_day(): 
    a=0;b=0
    a=check_year(yr)
   # print(a)
    b=check_month(mon)
    odd=(a+b)%7
   # print(odd)
    if(odd==0):
        print("SUNDAY-रविवार")   
    elif(odd==1):
        print("MONDAY-सोमवार")
    elif(odd==2):
        print("TUESDAY-मंगलवार")
    elif(odd==3):
        print("WEDNESDAY-बुधवार")
    elif(odd==4):
        print("THURSDAY-गुरुवार")
    elif(odd==5):
        print("FRIDAY-शुक्रवार")
    elif(odd==6):
        print("SATURDAY-शनिवार")
    else:
        print("sorry")  
    return odd  
print_day()


mon=["JANUARY","FEBRUARY","MARCH","APRIL","MAY","JUNE","JULY","AUGUST","SEPTEMBER","OCTOBER","NOVEMBER","DECEMBER"]
if yr%4==0:
    date=[31,29,31,30,31,30,31,31,30,31,30,31]
else:
    date=[31,28,31,30,31,30,31,31,30,31,30,31]    
i=0
c=1
odd=print_day()
#print(odd)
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
    
