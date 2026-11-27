class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        perimeter = 0
        row  = len(grid)
        col = len(grid[0])

        for i in range(0,row):
            for j in range(0,col):
                if grid[i][j]==1:
                    if(i==0 or grid[i-1][j]==0): #top
                        perimeter+=1
                    if (i==row-1 or grid[i+1][j]==0): #bottom
                        perimeter+=1
                    if (j ==0 or grid[i][j-1]==0): #left
                        perimeter +=1
                    if (j==col-1 or grid[i][j+1]==0): #right
                        perimeter +=1
        return perimeter 
        