def new_board():
    return [[' ']*3 for _ in range(3)]

def show(b):
    print("\n".join(["| " + " | ".join(r) + " |" for r in b]), "\n")

def win(b, p):
    return any(all(b[i][j]==p for j in range(3)) or all(b[j][i]==p for j in range(3)) for i in range(3)) \
        or all(b[i][i]==p for i in range(3)) or all(b[i][2-i]==p for i in range(3))

def draw(b):
    return all(c!=' ' for r in b for c in r)

def minimax(b, ai):
    if win(b,'X'): return 1
    if win(b,'O'): return -1
    if draw(b): return 0

    best = -10 if ai else 10
    for i in range(3):
        for j in range(3):
            if b[i][j]==' ':
                b[i][j] = 'X' if ai else 'O'
                best = max(best, minimax(b,0)) if ai else min(best, minimax(b,1))
                b[i][j] = ' '
    return best

def best_move(b):
    m, s = None, -10
    for i in range(3):
        for j in range(3):
            if b[i][j]==' ':
                b[i][j]='X'
                v=minimax(b,0)
                b[i][j]=' '
                if v>s: s, m = v, (i,j)
    return m

def main():
    b = new_board()
    show(b)
    while True:
        while True:
            r,c = map(int,input("Enter row col (0-2): ").split())
            if 0<=r<3 and 0<=c<3 and b[r][c]==' ':
                b[r][c]='O'; break
        if win(b,'O'): show(b); print("User wins!"); break
        if draw(b): show(b); print("Draw!"); break

        r,c = best_move(b)
        b[r][c]='X'
        show(b)
        if win(b,'X'): print("AI wins!"); break
        if draw(b): print("Draw!"); break

main()
