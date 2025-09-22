day,mon,yr=(input("Enter Date Month And Year In(dd/mm/yyy) Format:")).split()
day=int(day)
#mon=int(mon)
yr=int(yr)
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
#print(odd)
c=yr%100
d=c//4
#print(d)
e=c-d
#print(e)
f=((d*2)+(e))%7 
#print(f)
odd=odd+f
count=0
tot2=0
total=0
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
c=c+1
if(c%4==0):
    total=count+day+1    
else:
    total=count+day
#print(total)
tot2=total%7
odd=(odd+tot2)%7
#print(odd)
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




