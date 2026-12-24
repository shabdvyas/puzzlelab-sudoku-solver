PUZZLE='530070000600195000098000060800060003400803001700020006060000280000419005000080079'
def candidates(grid,r,c):
    used={grid[r][j] for j in range(9)}|{grid[i][c] for i in range(9)}|{grid[i][j] for i in range(r//3*3,r//3*3+3) for j in range(c//3*3,c//3*3+3)}
    return [d for d in range(1,10) if d not in used]
def solve(grid):
    options=[(len(candidates(grid,r,c)),r,c) for r in range(9) for c in range(9) if grid[r][c]==0]
    if not options: return grid
    _,r,c=min(options)
    for d in candidates(grid,r,c):
        grid[r][c]=d
        if solve(grid): return grid
        grid[r][c]=0
    return None
def valid(grid):
    want=set(range(1,10))
    return all({grid[r][c] for c in range(9)}==want and {grid[i][r] for i in range(9)}==want for r in range(9)) and all({grid[r][c] for r in range(br,br+3) for c in range(bc,bc+3)}==want for br in (0,3,6) for bc in (0,3,6))
def main():
    grid=[[int(PUZZLE[r*9+c]) for c in range(9)] for r in range(9)]
    solved=solve([row[:] for row in grid])
    for row in solved: print(' '.join(map(str,row)))
    assert solved and valid(solved) and all(grid[r][c] in (0,solved[r][c]) for r in range(9) for c in range(9))
    print('Self-check passed: solution is valid and respects every clue.')
if __name__=='__main__': main()
