#longest subarray(hashing method)
def longestSubarray(arr,k):
    maxLen=0
    sum=0
    n=len(arr)
    d={}
    for i in range(0,n):
        sum+=arr[i]
        if(sum==k):
            maxLen=i+1
        elif(sum-k in d):
            maxLen = max(maxLen , i-d[sum-k])
        if(sum not in d):
            d[sum]=i
    return maxLen
arr=list(map(int,input().split()))
k=int(input())
print(longestSubarray(arr,k))
