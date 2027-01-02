class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        box = set()
        for i in range(9): # Every box
            row = i % 3
            col = i // 3
            for j in range(9): # Every cell in 3x3 box
                x = j % 3 + row*3
                y = j // 3 + col*3
                n = board[y][x]
                if n == '.':
                    continue
                if n in box:
                    print("Box wrong:",box)
                    return False
                if n in rows[y]:
                    print("rows wrong:",y,rows[y],n)
                    return False
                if n in cols[x]:
                    print("cols wrong:",x,cols[x],n)
                    return False

                box.add(n)
                rows[y].add(n)
                cols[x].add(n)

            box = set()
        print(rows)
        print(cols)
        return True

                
