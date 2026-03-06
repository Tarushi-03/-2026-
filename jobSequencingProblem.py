#job sequencing problem(code studio)
#depending on the profits and the deadlines provided
#more deadline last prefrence of choise depending on the profit related
job=[[1,4,65],[2,3,70],[3,8,67]]
job.sort(key=lambda x:-x[2])
#print mat
maxDeadline=0
n=len(job)
for row in range(0,n):
    maxDeadline=max(maxDeadline,job[row][1])
days=[-1]*(maxDeadline+1)
maxProfit,count=0,0
for row in range(0,n):
    for i in range(job[row][1],0,-1):
        if(days[i]==-1):
            days[i]=job[row][0]
            maxProfit+=job[row][2]
            count+=1
            break
print(count,maxProfit)
                    


