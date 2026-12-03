# Q1
num=[12,7,19,4,25]
print("First: ",num[0])
print("Last: ",num[len(num)-1])

# Q2
color=["red","blue","green","yellow"]
print(color[2])

# Q3
foods=["bread","rice","pasta","soup","salad"]
print(foods[-2])

# Q4
score=[60,75,80,90]
score[1]=85
print(score)

# Q5
n=[3, 6 ,9, 12, 15 ,18]
print(n[:3])

# Q6
l=["a","b","c","d","e"]
print(l[2:])

# Q7
n=[2,4,6,8,10,12,14]
print(n[::2])

# Q8
s=["p","y","t","h","o"]
print(s[::-1])

# Q9
item=[5,10,15]
item.append(20)
print(item)

# Q10
n1=[1,2,3]
n1.extend([4,5])
print(n1)

# Q11
e=[4,2,4,7,4,9]
print(e.count(4))

# Q12
s=[6,4,5,354,69]
s.sort()
print(s)

# Q13
m=[
    [11,12,13],
    [21,22,23]
]
for i in m:
    for j in i:
        print(j,end=" ")
    print()

# Q14
m=[
    [1,2,3],
    [4,5,6]
]
for i in m:
    sum=0
    for j in i:
        sum+=j
    print(sum)

# Q15
m1=[
    [1,2],
    [3,4]
]
m2=[
    [5,6],
    [7,8]
]
for i in range(len(m1)):
    for j in range(len(m2)):
        print(m1[i][j]+m2[i][j],end=" ")
    print()