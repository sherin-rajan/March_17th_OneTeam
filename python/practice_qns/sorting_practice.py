#ask for how many elements in an array
#ask each one
#sort
#print most repeated element
#n=int(input("How many elements do you want to enter:"))
"""a=[]
for i in range(1,n):
    v=input(f"Enter value {i}:")
    a+=[v]"""
"""
a=[0]*n
for k in range(n):
    a[k]=int(input("Enter the Number:"))
a=sorted(a)
frq={}
for i in a:
    if i in frq:
        frq[i]+=1
    else:
        frq[i]=1
max_count=0
for h in frq:
    if frq[h]>max_count:
        max_count=frq[h]
        key=h
if max_count==1:
    print("Elements and its count:",frq)
else:
    print("Value:",key,"Count:",max_count)

#rearangement
l=[91,95,92,96,92,97,94]
l=l[: :2]+l[1: :2]
print(l)


#name and score as nested list, print name with second lowest score
#if more than one second lowest, print names in alphabetic order
details=[]
for _ in range(int(input())):
    name = input()
    score = float(input())
    details.append([name,score])
new_detail=sorted(details, key=lambda x: x[1])
small=new_detail[0][1]
for k in new_detail:
    if k[1]!=small:
        second=k[1]
        break
name=[]
for k in new_detail:
    if k[1]==second:
        name.append(k[0])
sort=sorted(name)
for k in sort:
    print(k)   """


"""
You are given a list of transactions. Each transaction contains a transaction ID, customer name and amount.
transactions = [
    {"id": 101, "customer": "Arun", "amount": 500},
    {"id": 102, "customer": "Meera", "amount": 800},
    {"id": 103, "customer": "Arun", "amount": 500},
    {"id": 104, "customer": "Rahul", "amount": 300},
    {"id": 102, "customer": "Meera", "amount": 800},
    {"id": 105, "customer": "Anu", "amount": 900}
]
Tasks:
1.	Identify transactions with duplicate transaction IDs.
2.	Display only unique transactions.
3.	Calculate the total amount of unique transactions.
4.	Display the customer who made the highest-value unique transaction.
Constraints:
•	Do not use set(), max(), sum(),sort(),sorted() or Counter().
•	Use loops, conditions and appropriate data structures.
•	The solution must work dynamically if the transaction data changes.
"""
transactions = [
    {"id": 101, "customer": "Arun", "amount": 500},
    {"id": 102, "customer": "Meera", "amount": 800},
    {"id": 103, "customer": "Arun", "amount": 500},
    {"id": 104, "customer": "Rahul", "amount": 300},
    {"id": 102, "customer": "Meera", "amount": 800},
    {"id": 105, "customer": "Anu", "amount": 900}
]

#Duplicate 
ids={}
duplicate_ids={}

for t in transactions:
    if t['id'] in ids:
        if t["id"] not in duplicate_ids:
            duplicate_ids[t['id']]=True
    else:
        ids[t['id']]=True

for id in duplicate_ids:
    print(f"Duplicate={id}")

unique={}
ids={}
i=0
for t in transactions:
    if t["id"] not in ids:
        unique[i]=t
        i+=1
        ids[t['id']]=True

print(unique)
for t in unique:
    print(unique[t])

total=0
for t in unique:
    total+=unique[t]["amount"]

print("Total=",total)

first=True
for t in unique:
    if first:
        highest=unique[t]["amount"]
        customer=unique[t]["customer"]
    elif highest<unique[t]["amount"]:
        highest=unique[t]["amount"]
        customer=unique[t]["customer"]

print(f"Highest amount is {highest} and customer is {customer}")

"""
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1
"""

for i in range(1, 6):
    for j in range(1,i+1):
        if (i+j) % 2 == 0:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()


