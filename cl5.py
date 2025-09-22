day1,mont1,yr1=(input("Enter Previous Date Month And Year In(dd/mm/yyy) Format:")).split()
day2,mont2,yr2=(input("Enter Date Month And Year In(dd/mm/yyy) Format:")).split()
check=["January","February","March","April","May","June","July","August","September","October","November","December"]
i=0
while(True):
    if(check[i]==mont1):
        break
    elif i==11:
        break
    i=i+1
mon1=i+1
print(mon1)
i=0
while(True):
    if(check[i]==mont2):
        break
    elif i==11:
        break
    i=i+1 
mon2=i+1 
print(mon2) 
day1=int(day1)
mon1=int(mon1)
yr1=int(yr1)
day2=int(day2)
mon2=int(mon2)
yr2=int(yr2)
mon3=0
yr3=yr2-yr1
if(mon2<mon1):
    yr3=yr3-1
if(mon2==mon1):
    if(day1>=day2):
        yr3=yr3-1
    else:
        pass 
    if(day1==day2):
        if(yr1<yr2):
            yr3=yr3+1   

if(day2>=day1):
    if(mon1==mon2):
        mon3=(12-mon1)+mon2
    else:
        mon3=(12-mon1)+(mon2)    
else:
    mon3=(12-mon1)+(mon2-1)
if(mon3>=12):
    mon3=mon3-12
print(mon3)    
if yr1%4==0:
    date1=[0,31,29,31,30,31,30,31,31,30,31,30,31]
else:
    date1=[0,31,28,31,30,31,30,31,31,30,31,30,31]    
if yr2%4==0:
    date2=[0,31,29,31,30,31,30,31,31,30,31,30,31]
else:
    date2=[0,31,28,31,30,31,30,31,31,30,31,30,31]        
day3=(date1[mon1]-day1)+day2
if(date1[mon1]==31 and day3>=31):
    day3=day3-31
if(date1[mon1]==30 and day3>=30):
    day3=day3-30 
if(date1[mon1]==28 and day3>=28):
    day3=day3-28
if(date1[mon1]==29 and day3>=29):
    day3=day3-29    
if day3==0:
    if mon1>mon2:
        mon3=mon3+1  
    if day1==day2 and mon1!=mon2:
        mon3=mon3-1       
print(yr3," Years ",mon3," Months ",day3, " Days")