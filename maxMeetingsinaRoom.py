#n meeting rooms(geekforgeeks)
def MaxMeetingRoom(start,end):
    mat=[]
    n=len(start)
    for i in range(0,n):
        mat.append([start[i],end[i]])
    mat.sort(key=lambda x:x[1])# mat sort in ascednding order #x[1] because end time is in 1st coloumn
    count=1
    endTime=mat[0][1]#storing the previously done meeting time
    for row in range(1,n):
        if(mat[row][0]>endTime):
            count+=1
            endTime=mat[row][1]
    return count
start=list(map(int,input().split()))
end=list(map(int,input().split()))
print(MaxMeetingRoom(start,end))

                
            
