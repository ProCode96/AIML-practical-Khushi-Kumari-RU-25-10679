"""Exp 12: Tic-Tac-Toe agent with minimax (title-based task)."""
WIN=((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))
def winner(b):
    for a,c,d in WIN:
        if b[a] and b[a]==b[c]==b[d]: return b[a]
    return "D" if all(b) else None
def minimax(board, player):
    w=winner(board)
    if w: return (1 if w=="X" else -1 if w=="O" else 0), None
    best=(-2,None) if player=="X" else (2,None)
    for i,v in enumerate(board):
        if v is None:
            b=board.copy(); b[i]=player
            score,_=minimax(b,"O" if player=="X" else "X")
            if (player=="X" and score>best[0]) or (player=="O" and score<best[0]): best=(score,i)
    return best
if __name__ == "__main__":
    board=["X","O","X",None,"O",None,None,None,None]
    score,move=minimax(board,"X"); print("Best move index (0-8):",move,"score:",score)
