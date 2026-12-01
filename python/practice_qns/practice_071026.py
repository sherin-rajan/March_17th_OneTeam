#numbers=list(map(int, input().split())) : user give like 10 20 30 40
#numbers=[int(input()) for _ in range(n)] : user give each as separate entry
"""n = int(input())
arr = list(map(int, input().split()))
arr=list(set(arr))
arr.sort()
print(arr[-2])"""

"""n=int(input())
l=[]
for _ in range(n):
    command=input().split()
    if command[0]=='insert':
        l.insert(int(command[1]),int(command[2]))
    elif command=='print':
        print(l)
    elif command=='remove':
        l.remove(int(command[1]))
    elif command=='append':
        l.append(int(command[1]))
    elif command=='pop':
        l.pop(int(command[1],int(command[2])))
    elif command=='sort':
        l.sort()
    elif command=='reverse':
        l.reverse()"""

"""s='The time for change is now . Now is the time for progress . The time for unity is now .'
f={}
for k in s.lower().split():
    if k=='.':
        continue
    if k in f:
        f[k]+=1
    else:
        f[k]=1
for k,v in f.items():
    print(k,"=",v)"""

"""
1
2 6
3 7 10
4 8 11 13
5 9 12 14 15
"""

for i in range(1,6):
    num=i
    n=4
    for j in range(1,i+1):
      print(num,end=" ")
      num+=n 
      n-=1 
    print()



        








