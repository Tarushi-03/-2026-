#leetcode 51:N queens(hard level back tracking)
''' Rules:
1.Each row should have only 1 queen
2.Each column should have only 1 queen
3.The queens should not attack each other(8 possible ways to attack)
'''
def solveQueens(n):
    def canWePlace(row,col,mat):
        #topleft
        r,c=row,col
        while(r>=0 and c>=0):
            if(mat[r][c] =='Q'):
                return False
            r-=1
            c-=1
        #top
        r,c=row,col
        while(r>=0):
            if(mat[r][c] =='Q'):
                return False
            r-=1
        #top-right
        r,c=row,col
        while(r>=0 and c<n):
            if(mat[r][c]=='Q'):
                return False
            r-=1
            c+=1
        return True      
    def backtrack(row,mat,ans,n):
        if(row==n):
            temp=[]
            for r in mat:
                temp.append(''.join(r))
            ans.append(temp)
            return
        for col in range(0,n):
            if(canWePlace(row,col,mat)):#canweplace(rules) is a fucntion which gives true or false by which elements are placed in the matrix
                mat[row][col]="Q"
                backtrack(row+1,mat,ans,n)
                mat[row][col]="."
    mat=[]
    for i in range(0,n):
        list=['.']*n # [.] is empty space #creation of matrix
        mat.append(list)
    row=0
    ans=[]
    backtrack(row,mat,ans,n)
    return ans
n=int(input())
print(solveQueens(n))
