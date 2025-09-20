#find runneruo score
li=list(map(int,input().split(",")))
li=list(set(li))
li.sort(reverse=True)
print(li[1])


le=list(map(int,input().split()))
le=list(set(le))
le.sort()
print(le[1])