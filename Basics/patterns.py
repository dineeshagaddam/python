#*****
#*****
#*****
#*****
#*****
for i in range(5):
    stars=""
    for j in range(5):
        stars+="*"
    print(stars)
#*
#**
#***
#****
#*****
for i in range(4):
    stars=""
    for j in range(i+1):
        stars+="*"
    print(stars)
#1
#12
#123
#1234
#12345
for i in range(5):
    stars=""
    for j in range(1,i+2):
        stars+=str(j)
    print(stars)
#1
#22
#333
#4444
#55555
for i in range(5):
    stars=""
    for j in range(i+1):
        stars+=str(i+1)
    print(stars)
#*****
#****
#***
#**
#*
for i in range(5):
    stars=""
    for j in range(5-i):
        stars+="*"
    print(stars)
#12345
#1234
#123
#12
#1
for i in range(5):
    stars=""
    for j in range(1,6-i):
        stars+=str(j)
    print(stars)
    #*
   #***
  #*****
 #*******
#*********
for i in range(5):
    stars=""
    for k in range(4-i):
        stars+=" "
    for j in range(2*i+1):
        stars+="*"
    print(stars)
#*********
# *******
#  *****
#   ***
#    *
for i in range(5):
    stars=""
    for k in range(i):
        stars+=" "
    for j in range(9-2*i):
        stars+="*"
    print(stars)
#*
#**
#***
#****
#*****
#****
#***
#**
#*
for  i in range(5):
    stars=""
    for j in range(i+1):
        stars+="*"
    print(stars)
for i in range(4):
    stars=""
    for j in range(4-i):
        stars+="*"
    print(stars)
#1 
#0 1 
#1 0 1 
#0 1 0 1 
#1 0 1 0 1
for i in range(5):
    stars=""
    for j in range(i+1):
        if((i%2==0 and j%2==0)or (i%2==1 and j%2==1)):
         stars+=str(1)+" "
        else:
         stars+=str(0)+" "
    print(stars)
#1        1
#12      21
#123    321
#1234  4321
#1234554321
for i in range(5):
    left=""
    right=""
    for j in range(1,2+i):
        left+=str(j)
    for k in range(4-i):
        right+="  "
    for j in range(i+1,0,-1):
        right+=str(j)
    print(left+right)
#1 
#2 3 
#4 5 6 
#7 8 9 10 
#11 12 13 14 15
num=1
for i in range(5):
    stars=""
    for j in range(i+1):
        stars+=str(num)+" "
        num+=1
    print(stars)
#A
#AB
#ABC
#ABCD
#ABCDE
char=65
for i in range(5):
    stars=""
    for j in range(i+1):
        stars+=chr(char)
        char+=1
    char=65
    print(stars)
#ABCDE
#ABCD
#ABC
#AB
#A
char=65
for i in range(5):
    stars=""
    for j in range(5-i):
        stars+=chr(char)
        char+=1
    char=65
    print(stars)
#A
#BB
#CCC
#DDDD
#EEEEE
char=65
for i in range(5):
    stars=""
    for j in range(i+1):
        stars+=chr(char)
    char+=1
    print(stars)
#    A
#   ABA
#  ABCBA
# ABCDCBA
#ABCDEDCBA
char=65
for i in range(5):
    stars=""
    for k in range(4-i):
        stars+=" "
    for j in range(2*i+1):
        val=(2*i+1)//2
        stars+=chr(char)
        if(j<val):
            char+=1
        else:
            char-=1
    char=65
    print(stars)
#E 
#D E 
#C D E 
#B C D E 
#A B C D E
char=69
for i in range(5):
    stars=""
    for j in range(69-i,70):
        stars+=chr(j)+" "
    print(stars)
#**********
#****  ****
#***    ***
#**      **
#*        *
#*        *
#**      **
#***    ***
#****  ****
#**********
for i in range(5):
    left=""
    right=""
    for j in range(5-i):
        left+="*"
    for k in range(i):
        right+="  "
    for i in range(5-i):
        right+="*"
    print(left+right)
for i in range(5):
    left=""
    right=""
    for j in range(i+1):
        left+="*"
    for k in range(4-i):
        right+="  "
    for i in range(i+1):
        right+="*"
    print(left+right)
#*        *
#**      **
#***    ***
#****  ****
#**********
#****  ****
#***    ***
#**      **
#*        *
for i in range(5):
    left=""
    right=""
    for j in range(i+1):
        left+="*"
    for k in range(4-i):
        right+="  "
    for j in range(i+1):
        right+="*"
    print(left+right)
for i in range(4):
    left=""
    right=""
    for j in range(4-i):
        left+="*"
    for k in range(i):
        right+="  "
    for j in range(4-i):
        right+="*"
    print(left+"  "+right)
#*****
#*   *
#*   *
#*   *
#*****
for i in range(5):
    stars=""
    for j in range(5):
        if(i==0 or j==0 or i==4 or j==4):
            stars+="*"
        else:
            stars+=" "
    print(stars)
# 4 4 4 4 4 4 4  
# 4 3 3 3 3 3 4  
# 4 3 2 2 2 3 4  
# 4 3 2 1 2 3 4  
# 4 3 2 2 2 3 4  
# 4 3 3 3 3 3 4  
# 4 4 4 4 4 4 4
n=4
s=2*n-1
for i in range(s):
    stars=""
    for j in range(s):
        mini=min(i,j)
        maxi=max(i,j)
        f_min=n-mini
        f_max=n+maxi-(s-1)
        point=max(f_min,f_max)
        stars+=str(point)+"  "
    print(stars)










