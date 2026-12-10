class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        totalGrid = []
        for g in grid:
            totalGrid.extend(g)
        print(totalGrid)

        for i in range(k):
            val = totalGrid.pop() 
            totalGrid.insert(0, val)
        


        bigcount = 0
        count = 0

        while count < len(grid):
            val_count = 0
            while val_count < len(grid[count]):
                grid[count][val_count] = totalGrid[bigcount]
                bigcount += 1
                val_count += 1
            count += 1
        
        print(grid)
        return grid