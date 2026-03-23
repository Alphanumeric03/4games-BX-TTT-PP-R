import pygame
import sys
import os

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ARCADE HUB — 4 Games")

# ── Colors ──
BG       = (8,   8,  16)
SURFACE  = (15,  15, 26)
BORDER   = (30,  30, 58)
ACCENT1  = (255, 45,  85)   # red/pink
ACCENT2  = (0,  170, 255)   # cyan
ACCENT3  = (255, 215,  0)   # gold
ACCENT4  = (57,  255, 20)   # green
DIM      = (85,  85, 119)
WHITE    = (224, 224, 240)

clock = pygame.time.Clock()

try:
    title_font  = pygame.font.SysFont("impact", 90)
    sub_font    = pygame.font.SysFont("couriernew", 16)
    card_font   = pygame.font.SysFont("impact", 38)
    small_font  = pygame.font.SysFont("couriernew", 13)
    btn_font    = pygame.font.SysFont("couriernew", 14)
except:
    title_font  = pygame.font.Font(None, 90)
    sub_font    = pygame.font.Font(None, 18)
    card_font   = pygame.font.Font(None, 40)
    small_font  = pygame.font.Font(None, 22)
    btn_font    = pygame.font.Font(None, 22)

GAMES = [
    {"id": "ping",   "emoji": "PONG",    "name": "PING PONG",  "color": ACCENT2,
     "desc": "Classic paddle battle",    "keys": "W/S  vs  UP/DOWN",   "num": "01"},
    {"id": "boxing", "emoji": "BOXING",  "name": "BOXING",     "color": ACCENT1,
     "desc": "Punch & block to win",     "keys": "WASD+SPC  vs  ARROWS+ENTER", "num": "02"},
    {"id": "racing", "emoji": "RACE",    "name": "RACING",     "color": ACCENT3,
     "desc": "3-lap race around track",  "keys": "WASD  vs  ARROW KEYS","num": "03"},
    {"id": "ttt",    "emoji": "XO",      "name": "TIC TAC TOE","color": ACCENT4,
     "desc": "Three in a row tactics",   "keys": "MOUSE CLICK",         "num": "04"},
]

def draw_hub(hovered):
    screen.fill(BG)

    # scanlines
    for y in range(0, HEIGHT, 4):
        pygame.draw.line(screen, (0,0,0,30), (0,y), (WIDTH,y))

    # Title
    t = title_font.render("ARCADE HUB", True, ACCENT1)
    screen.blit(t, (WIDTH//2 - t.get_width()//2, 28))
    s = sub_font.render("4 GAMES  ·  2 PLAYERS  ·  1 APP", True, DIM)
    screen.blit(s, (WIDTH//2 - s.get_width()//2, 112))

    # Cards 2x2
    cols, rows = 2, 2
    cw, ch = 390, 170
    gx, gy = 30, 150
    gap = 20

    rects = []
    for i, g in enumerate(GAMES):
        col = i % cols
        row = i // cols
        x = gx + col * (cw + gap)
        y = gy + row * (ch + gap) + 40

        rect = pygame.Rect(x, y, cw, ch)
        rects.append(rect)

        border_col = g["color"] if hovered == i else BORDER
        alpha = 40 if hovered == i else 20

        # card bg
        surf = pygame.Surface((cw, ch), pygame.SRCALPHA)
        r, gg, b = g["color"]
        surf.fill((r, gg, b, alpha))
        screen.blit(surf, (x, y))
        pygame.draw.rect(screen, border_col, rect, 1)

        # corner clip decoration
        pygame.draw.line(screen, g["color"], (x+cw-16, y), (x+cw, y+16), 1)

        # number (faint)
        num_surf = title_font.render(g["num"], True, (255,255,255))
        num_surf.set_alpha(15)
        screen.blit(num_surf, (x + cw - num_surf.get_width() - 10, y + 2))

        # emoji label
        em = card_font.render(g["emoji"], True, g["color"])
        screen.blit(em, (x+16, y+14))

        # name
        nm = card_font.render(g["name"], True, g["color"])
        screen.blit(nm, (x+16, y+52))

        # desc
        ds = small_font.render(g["desc"], True, DIM)
        screen.blit(ds, (x+16, y+88))

        # keys
        ks = small_font.render(g["keys"], True, DIM)
        screen.blit(ks, (x+16, y+106))

        # play button
        btn_rect = pygame.Rect(x+16, y+ch-36, 80, 24)
        pygame.draw.rect(screen, g["color"], btn_rect)
        bt = btn_font.render("PLAY >", True, BG)
        screen.blit(bt, (btn_rect.x+8, btn_rect.y+5))

    return rects


def run_game(game_id):
    """Launch a sub-game module."""
    import importlib
    mod_map = {
        "ping":   "games.ping_pong",
        "boxing": "games.boxing",
        "racing": "games.racing",
        "ttt":    "games.tic_tac_toe",
    }
    try:
        mod = importlib.import_module(mod_map[game_id])
        mod.run(screen, clock)
    except Exception as e:
        print(f"Error launching {game_id}: {e}")


def main():
    hovered = -1
    running = True
    while running:
        mx, my = pygame.mouse.get_pos()
        card_rects = draw_hub(hovered)

        hovered = -1
        for i, r in enumerate(card_rects):
            if r.collidepoint(mx, my):
                hovered = i

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, r in enumerate(card_rects):
                    if r.collidepoint(mx, my):
                        run_game(GAMES[i]["id"])
                        # re-set display after sub-game may have resized
                        pygame.display.set_mode((WIDTH, HEIGHT))
                        pygame.display.set_caption("ARCADE HUB — 4 Games")

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
