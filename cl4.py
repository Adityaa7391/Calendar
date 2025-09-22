mon,yr=(input("Enter Month And Year:")).split()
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
    print(count)
    if(c%4==0):
        if(count==0 or count==31):
            total=count+day    
        else:
            total=count+day+1   
    else:
        total=count+day
    print(total)
    tot2=total%7
    return tot2
def print_day(): 
    a=0;b=0
    a=check_year(yr)
    b=check_month(mon)
    odd=(a+b)%7
    return odd  
mon1=["January","February","March","April","May","June","July","August","September","October","November","December"]
mon2=["01","02","03","04","05","06","07","08","09","10","11","12"]
if yr%4==0:
    date=[31,29,31,30,31,30,31,31,30,31,30,31]
else:
    date=[31,28,31,30,31,30,31,31,30,31,30,31]    
i=0
c=1
odd=print_day()
n=-1
val=1
#print("    CALENDAR OF YEAR "+str(yr))
print("        ",mon," "+str(yr))
print("Sun  Mon  Tue  Wed  Thu  Fri  Sat")
while(True):
        if mon==mon1[i] or mon==mon2[i]:
            if c>date[i]:
                break  
            if val==1:
                print(' '*(odd*5),sep='',end='')
                val=0
            else:
                 if (c+odd-1)%7==0:
                    print()
                 if c<10:
                    print(c,sep='',end='    ')
                 else:
                    print(c,sep='',end='   ')    
                 c=c+1
        else:
            i=i+1       
    
