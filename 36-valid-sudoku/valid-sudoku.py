class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set () for _ in range(9)]

        for i in range (9):
            for j in range(9):
                element = board[i][j]
                if element == ".":
                    continue
                
                boxid = (i//3)*3 + (j//3)

                if element in rows[i] or element in cols[j] or element in boxes[boxid]:
                    return False

                rows[i].add(element)
                cols[j].add(element)
                boxes[boxid].add(element)
        return True 

                
        