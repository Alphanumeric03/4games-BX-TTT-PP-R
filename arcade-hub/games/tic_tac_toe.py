"""Tic Tac Toe — called by main hub via run(screen, clock)."""
import pygame
import sys

W, H = 700, 720

BG      = (8,  8, 16)
SURFACE = (14, 14, 26)
BORDER  = (30, 30, 58)
RED     = (255, 45,  85)
BLUE    = (  0,170, 255)
GOLD    = (255,215,   0)
WHITE   = (224,224, 240)
DIM     = ( 60, 60,  90)
GREEN   = ( 57,255,  20)

try:
    title_font = pygame.font.SysFont("impact", 52)
    mark_font  = pygame.font.SysFont("impact", 110)
    hud_font   = pygame.font.SysFont("impact", 44)
    info_font  = pygame.font.SysFont("couriernew", 14)
    msg_font   = pygame.font.SysFont("impact", 60)
except:
    title_font = pygame.font.Font(None, 54)
    mark_font  = pygame.font.Font(None, 110)
    hud_font   = pygame.font.Font(None, 46)
    info_font  = pygame.font.Font(None, 20)
    msg_font   = pygame.font.Font(None, 62)

CELL   = 170
GRID_X = (W - 3 * CELL) // 2
GRID_Y = 180
GRID_W = 3 * CELL
GRID_H = 3 * CELL


def check_winner(board):
    lines = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6),
    ]
    for a,b,c in lines:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], (a,b,c)
    if all(board):
        return "Draw", None
    return None, None


def run(screen, clock):
    pygame.display.set_mode((W, H))
    pygame.display.set_caption("Tic Tac Toe  |  ESC = Hub")

    def new_game():
        return [""] * 9, "X", False, None, None

    board, cur, over, winner, win_line = new_game()
    scores = {"X": 0, "O": 0, "Draw": 0}

    running = True
    while running:
        clock.tick(60)
        mx, my = pygame.mouse.get_pos()

        # hover cell
        hov = -1
        if GRID_X <= mx <= GRID_X + GRID_W and GRID_Y <= my <= GRID_Y + GRID_H:
            col = (mx - GRID_X) // CELL
            row = (my - GRID_Y) // CELL
            idx = row * 3 + col
            if 0 <= idx <= 8 and not board[idx]:
                hov = idx

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if event.key == pygame.K_r:
                    board, cur, over, winner, win_line = new_game()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not over:
                if hov >= 0:
                    board[hov] = cur
                    winner, win_line = check_winner(board)
                    if winner:
                        over = True
                        scores[winner] = scores.get(winner, 0) + 1
                    else:
                        cur = "O" if cur == "X" else "X"

        # ── Draw ──
        screen.fill(BG)

        # title
        tt = title_font.render("TIC  TAC  TOE", True, GOLD)
        screen.blit(tt, (W//2 - tt.get_width()//2, 18))

        # scoreboard
        sx = hud_font.render(f"X  {scores['X']}", True, RED)
        so = hud_font.render(f"{scores['O']}  O", True, BLUE)
        sd = info_font.render(f"DRAWS: {scores['Draw']}", True, DIM)
        screen.blit(sx, (W//2 - 120 - sx.get_width()//2, 80))
        screen.blit(so, (W//2 + 120 - so.get_width()//2, 80))
        screen.blit(sd, (W//2 - sd.get_width()//2, 128))

        # grid lines
        lw = 6
        for i in range(1, 3):
            pygame.draw.line(screen, BORDER,
                (GRID_X + i*CELL, GRID_Y),
                (GRID_X + i*CELL, GRID_Y + GRID_H), lw)
            pygame.draw.line(screen, BORDER,
                (GRID_X, GRID_Y + i*CELL),
                (GRID_X + GRID_W, GRID_Y + i*CELL), lw)

        # cells
        for idx in range(9):
            row, col = divmod(idx, 3)
            cx = GRID_X + col * CELL
            cy = GRID_Y + row * CELL

            # highlight
            is_win = win_line and idx in win_line
            if is_win:
                s = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
                s.fill((255,215,0,40))
                screen.blit(s, (cx, cy))
            elif hov == idx:
                s = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
                col_hint = (255,45,85,25) if cur == "X" else (0,170,255,25)
                s.fill(col_hint)
                screen.blit(s, (cx, cy))

            val = board[idx]
            if val:
                col_c = RED if val == "X" else BLUE
                # glow
                gs = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
                r,g,b = col_c
                mk = mark_font.render(val, True, (r,g,b,60))
                gs.blit(mk, (CELL//2 - mk.get_width()//2, CELL//2 - mk.get_height()//2))
                screen.blit(gs, (cx, cy))
                mk2 = mark_font.render(val, True, col_c)
                screen.blit(mk2, (cx + CELL//2 - mk2.get_width()//2,
                                   cy + CELL//2 - mk2.get_height()//2))

        # win line stroke
        if win_line and winner != "Draw":
            cells = [win_line[0], win_line[2]]
            def cell_center(i):
                r, c = divmod(i, 3)
                return (GRID_X + c*CELL + CELL//2, GRID_Y + r*CELL + CELL//2)
            pygame.draw.line(screen, GOLD,
                cell_center(cells[0]), cell_center(cells[1]), 8)

        # status
        if over:
            ov = pygame.Surface((W, H), pygame.SRCALPHA)
            ov.fill((0,0,0,130))
            screen.blit(ov, (0,0))
            if winner == "Draw":
                wt = msg_font.render("DRAW!", True, GOLD)
            else:
                col_c = RED if winner == "X" else BLUE
                wt = msg_font.render(f"{winner}  WINS!", True, col_c)
            screen.blit(wt, (W//2 - wt.get_width()//2, H//2 - 44))
            rt = info_font.render("R = new game   ESC = hub", True, WHITE)
            screen.blit(rt, (W//2 - rt.get_width()//2, H//2 + 22))
        else:
            col_c = RED if cur == "X" else BLUE
            turn = info_font.render(f"{cur}'S TURN  —  click a cell", True, col_c)
            screen.blit(turn, (W//2 - turn.get_width()//2, GRID_Y + GRID_H + 18))
            hint = info_font.render("R = restart   ESC = hub", True, DIM)
            screen.blit(hint, (W//2 - hint.get_width()//2, GRID_Y + GRID_H + 42))

        pygame.display.flip()
