"""Ping Pong — called by main hub via run(screen, clock)."""
import pygame
import sys
import random

WHITE  = (224, 224, 240)
BLACK  = (5,   5,  15)
CYAN   = (0,  170, 255)
RED    = (255, 45,  85)
DIM    = (60,  60,  90)
GOLD   = (255, 215,  0)
BG     = (5,   5,  12)

W, H = 900, 600
PADDLE_W, PADDLE_H = 14, 90
BALL_R = 9
PADDLE_SPD = 7
WIN_SCORE  = 7

try:
    hud_font  = pygame.font.SysFont("impact", 72)
    msg_font  = pygame.font.SysFont("impact", 52)
    info_font = pygame.font.SysFont("couriernew", 15)
except:
    hud_font  = pygame.font.Font(None, 72)
    msg_font  = pygame.font.Font(None, 52)
    info_font = pygame.font.Font(None, 20)


def reset_ball(dx_sign=1):
    angle = random.uniform(-0.6, 0.6)
    spd = 6
    return {
        "x": W // 2, "y": H // 2,
        "dx": spd * dx_sign,
        "dy": spd * angle,
    }


def draw_glow_rect(surface, color, rect, blur=12):
    pygame.draw.rect(surface, color, rect)


def run(screen, clock):
    pygame.display.set_mode((W, H))
    pygame.display.set_caption("Ping Pong — 2 Players  |  ESC = Hub")

    lp = pygame.Rect(30, H//2 - PADDLE_H//2, PADDLE_W, PADDLE_H)
    rp = pygame.Rect(W - 30 - PADDLE_W, H//2 - PADDLE_H//2, PADDLE_W, PADDLE_H)
    ball = reset_ball()
    scores = [0, 0]
    game_over = False
    winner_text = ""

    running = True
    while running:
        dt = clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return  # back to hub
                if event.key == pygame.K_r:
                    lp.y = rp.y = H//2 - PADDLE_H//2
                    ball = reset_ball()
                    scores = [0, 0]
                    game_over = False
                    winner_text = ""

        keys = pygame.key.get_pressed()

        if not game_over:
            # paddles
            if keys[pygame.K_w] and lp.top > 0:        lp.y -= PADDLE_SPD
            if keys[pygame.K_s] and lp.bottom < H:     lp.y += PADDLE_SPD
            if keys[pygame.K_UP] and rp.top > 0:       rp.y -= PADDLE_SPD
            if keys[pygame.K_DOWN] and rp.bottom < H:  rp.y += PADDLE_SPD

            # ball
            ball["x"] += ball["dx"]
            ball["y"] += ball["dy"]

            # wall bounce
            if ball["y"] - BALL_R <= 0:
                ball["y"] = BALL_R; ball["dy"] = abs(ball["dy"])
            if ball["y"] + BALL_R >= H:
                ball["y"] = H - BALL_R; ball["dy"] = -abs(ball["dy"])

            # paddle bounce
            bx, by = ball["x"], ball["y"]
            if (ball["dx"] < 0 and bx - BALL_R <= lp.right and
                    lp.top <= by <= lp.bottom):
                ball["dx"] = abs(ball["dx"]) * 1.05
                rel = (by - lp.centery) / (PADDLE_H / 2)
                ball["dy"] = rel * 7
            if (ball["dx"] > 0 and bx + BALL_R >= rp.left and
                    rp.top <= by <= rp.bottom):
                ball["dx"] = -abs(ball["dx"]) * 1.05
                rel = (by - rp.centery) / (PADDLE_H / 2)
                ball["dy"] = rel * 7

            # cap speed
            ball["dx"] = max(-15, min(15, ball["dx"]))
            ball["dy"] = max(-12, min(12, ball["dy"]))

            # scoring
            if ball["x"] < 0:
                scores[1] += 1
                ball = reset_ball(1)
            if ball["x"] > W:
                scores[0] += 1
                ball = reset_ball(-1)

            if scores[0] >= WIN_SCORE:
                game_over = True; winner_text = "P1  WINS!"
            elif scores[1] >= WIN_SCORE:
                game_over = True; winner_text = "P2  WINS!"

        # ── Draw ──
        screen.fill(BG)

        # centre dashed line
        for y in range(0, H, 28):
            pygame.draw.rect(screen, DIM, (W//2 - 1, y, 3, 14))

        # paddles (glow effect via layered rects)
        for surf_col, alpha, rect, col in [
            (*CYAN[:3], 60, lp, CYAN),
            (*RED[:3],  60, rp, RED),
        ]:
            s = pygame.Surface((rect.w + 20, rect.h + 20), pygame.SRCALPHA)
            pygame.draw.rect(s, (*col, 50), (10, 10, rect.w, rect.h))
            screen.blit(s, (rect.x - 10, rect.y - 10))

        pygame.draw.rect(screen, CYAN, lp)
        pygame.draw.rect(screen, RED,  rp)

        # ball glow
        gs = pygame.Surface((BALL_R*4, BALL_R*4), pygame.SRCALPHA)
        pygame.draw.circle(gs, (255,255,255,40), (BALL_R*2, BALL_R*2), BALL_R*2)
        screen.blit(gs, (int(ball["x"]) - BALL_R*2, int(ball["y"]) - BALL_R*2))
        pygame.draw.circle(screen, WHITE, (int(ball["x"]), int(ball["y"])), BALL_R)

        # scores
        s1 = hud_font.render(str(scores[0]), True, CYAN)
        s2 = hud_font.render(str(scores[1]), True, RED)
        screen.blit(s1, (W//4 - s1.get_width()//2, 14))
        screen.blit(s2, (3*W//4 - s2.get_width()//2, 14))

        # labels
        p1l = info_font.render("P1  W/S", True, DIM)
        p2l = info_font.render("P2  UP/DOWN", True, DIM)
        screen.blit(p1l, (W//4 - p1l.get_width()//2, H - 24))
        screen.blit(p2l, (3*W//4 - p2l.get_width()//2, H - 24))

        hint = info_font.render("R = restart   ESC = hub", True, DIM)
        screen.blit(hint, (W//2 - hint.get_width()//2, H - 24))

        if game_over:
            # dim overlay
            ov = pygame.Surface((W, H), pygame.SRCALPHA)
            ov.fill((0,0,0,140))
            screen.blit(ov, (0,0))
            wt = msg_font.render(winner_text, True, GOLD)
            screen.blit(wt, (W//2 - wt.get_width()//2, H//2 - 50))
            rt = info_font.render("R = restart   ESC = hub", True, WHITE)
            screen.blit(rt, (W//2 - rt.get_width()//2, H//2 + 20))

        pygame.display.flip()
