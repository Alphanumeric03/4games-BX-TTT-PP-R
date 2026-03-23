"""Boxing — called by main hub via run(screen, clock)."""
import pygame
import sys

W, H = 1000, 580

BG      = (5,  5, 12)
RED     = (255, 45,  85)
BLUE    = (0,  170, 255)
SKIN    = (255, 208, 160)
GOLD    = (255, 215,   0)
WHITE   = (224, 224, 240)
DIM     = (60,  60,  90)
MAT     = (28,  10,  10)
ROPE    = (180,  20,  30)

try:
    hud_font  = pygame.font.SysFont("impact", 52)
    msg_font  = pygame.font.SysFont("impact", 64)
    info_font = pygame.font.SysFont("couriernew", 13)
    tag_font  = pygame.font.SysFont("impact", 18)
except:
    hud_font  = pygame.font.Font(None, 52)
    msg_font  = pygame.font.Font(None, 64)
    info_font = pygame.font.Font(None, 18)
    tag_font  = pygame.font.Font(None, 22)

BAR_W = 220
RING_Y = 300   # ring floor y


class Boxer:
    def __init__(self, x, color, name, facing_right):
        self.x = x
        self.y = RING_Y - 120   # feet at ring
        self.w, self.h = 56, 120
        self.color = color
        self.name = name
        self.facing_right = facing_right
        self.hp = 100
        self.speed = 5
        self.punching = False
        self.punch_timer = 0
        self.blocking = False
        self.hit_cool = 0
        self.wins = 0
        self.flash = 0   # hit flash frames

    def move(self, keys, left_k, right_k, punch_k, block_k, other):
        dx = 0
        if keys[left_k]:  dx = -self.speed; self.facing_right = False
        if keys[right_k]: dx =  self.speed; self.facing_right = True
        nx = self.x + dx
        margin = 60
        if margin <= nx <= W - margin - self.w:
            overlap = (nx < other.x + other.w and nx + self.w > other.x)
            if not overlap:
                self.x = nx

        if keys[punch_k] and not self.punching and self.hit_cool == 0:
            self.punching = True
            self.punch_timer = 15
        self.blocking = bool(keys[block_k])

        if self.punch_timer > 0:
            self.punch_timer -= 1
            if self.punch_timer == 0:
                self.punching = False
                self.hit_cool = 20
        if self.hit_cool > 0: self.hit_cool -= 1
        if self.flash > 0:    self.flash -= 1

    def punch_rect(self):
        if not self.punching:
            return None
        reach = 48
        if self.facing_right:
            return pygame.Rect(self.x + self.w, self.y + 20, reach, 36)
        else:
            return pygame.Rect(self.x - reach, self.y + 20, reach, 36)

    def body_rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

    def take_hit(self, dmg):
        if self.blocking:
            dmg = max(1, dmg // 4)
        self.hp = max(0, self.hp - dmg)
        self.flash = 8

    def draw(self, screen):
        col = (255, 200, 200) if self.flash % 2 == 0 and self.flash > 0 else self.color

        # glow aura
        s = pygame.Surface((self.w + 24, self.h + 24), pygame.SRCALPHA)
        pygame.draw.rect(s, (*self.color, 35), (12, 12, self.w, self.h))
        screen.blit(s, (self.x - 12, self.y - 12))

        # body
        pygame.draw.rect(screen, col, self.body_rect())
        pygame.draw.rect(screen, (0,0,0), self.body_rect(), 2)

        # head
        hx = self.x + self.w // 2
        hy = self.y - 22
        pygame.draw.circle(screen, SKIN, (hx, hy), 24)
        pygame.draw.circle(screen, (0,0,0), (hx, hy), 24, 2)

        # gloves
        gr = 17
        if self.punching:
            if self.facing_right:
                g1 = (self.x + self.w + 22, self.y + 38)
                g2 = (self.x + 18, self.y + 76)
            else:
                g1 = (self.x - 22, self.y + 38)
                g2 = (self.x + self.w - 18, self.y + 76)
        else:
            if self.facing_right:
                g1 = (self.x + self.w - 8, self.y + 28)
                g2 = (self.x + 18, self.y + 28)
            else:
                g1 = (self.x + 8, self.y + 28)
                g2 = (self.x + self.w - 18, self.y + 28)
        for g in [g1, g2]:
            pygame.draw.circle(screen, col, g, gr)
            pygame.draw.circle(screen, (0,0,0), g, gr, 2)

        # block flash
        if self.blocking:
            bt = tag_font.render("BLOCK", True, GOLD)
            screen.blit(bt, (self.x + self.w//2 - bt.get_width()//2, self.y - 52))

    def draw_hud(self, screen, bar_x):
        # health bar bg
        pygame.draw.rect(screen, (30,10,10), (bar_x, 16, BAR_W, 22))
        fill_w = int((self.hp / 100) * BAR_W)
        pygame.draw.rect(screen, self.color, (bar_x, 16, fill_w, 22))
        pygame.draw.rect(screen, WHITE, (bar_x, 16, BAR_W, 22), 1)
        # name + wins
        nt = info_font.render(f"{self.name}  WINS: {self.wins}", True, self.color)
        screen.blit(nt, (bar_x, 42))


def run(screen, clock):
    pygame.display.set_mode((W, H))
    pygame.display.set_caption("Boxing Championship  |  ESC = Hub")

    red  = Boxer(180, RED,  "RED",  True)
    blue = Boxer(720, BLUE, "BLUE", False)
    red_wins_total = blue_wins_total = 0
    game_over = False
    winner_text = ""

    running = True
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if event.key == pygame.K_r and game_over:
                    rw, bw = red.wins, blue.wins
                    red  = Boxer(180, RED,  "RED",  True)
                    blue = Boxer(720, BLUE, "BLUE", False)
                    red.wins, blue.wins = rw, bw
                    game_over = False
                    winner_text = ""

        keys = pygame.key.get_pressed()

        if not game_over:
            red.move(keys,  pygame.K_a, pygame.K_d,     pygame.K_SPACE,  pygame.K_s,    blue)
            blue.move(keys, pygame.K_LEFT, pygame.K_RIGHT, pygame.K_RETURN, pygame.K_DOWN, red)

            # punch collision
            rp = red.punch_rect()
            bp = blue.punch_rect()
            if rp and blue.hit_cool == 0 and rp.colliderect(blue.body_rect()):
                blue.take_hit(10); blue.hit_cool = 30
            if bp and red.hit_cool == 0 and bp.colliderect(red.body_rect()):
                red.take_hit(10);  red.hit_cool = 30

            if red.hp <= 0:
                blue.wins += 1; game_over = True; winner_text = "BLUE  WINS!"
            elif blue.hp <= 0:
                red.wins += 1;  game_over = True; winner_text = "RED  WINS!"

        # ── Draw ──
        screen.fill(BG)

        # ring mat
        pygame.draw.rect(screen, MAT, (40, RING_Y, W - 80, H - RING_Y))
        for ry in range(RING_Y + 30, H, 50):
            pygame.draw.line(screen, (40,15,15), (40, ry), (W-40, ry), 1)

        # ropes
        for ry in [RING_Y - 10, RING_Y + 8, RING_Y + 26]:
            pygame.draw.line(screen, ROPE, (40, ry), (W-40, ry), 4)
        # corner posts
        for cx in [40, W-40]:
            pygame.draw.rect(screen, GOLD, (cx-5, RING_Y-30, 10, H-RING_Y+30))

        red.draw(screen)
        blue.draw(screen)

        # HUD bars
        red.draw_hud(screen, 50)
        blue.draw_hud(screen, W - 50 - BAR_W)

        # controls hint
        c1 = info_font.render("RED: A/D  SPACE=punch  S=block", True, DIM)
        c2 = info_font.render("BLUE: ←/→  ENTER=punch  ↓=block", True, DIM)
        screen.blit(c1, (W//2 - c1.get_width()//2 - 160, H - 22))
        screen.blit(c2, (W//2 - c2.get_width()//2 + 160, H - 22))
        esc = info_font.render("R=restart  ESC=hub", True, DIM)
        screen.blit(esc, (W//2 - esc.get_width()//2, H - 22))

        if game_over:
            ov = pygame.Surface((W, H), pygame.SRCALPHA)
            ov.fill((0,0,0,150))
            screen.blit(ov, (0,0))
            wt = msg_font.render(winner_text, True, GOLD)
            screen.blit(wt, (W//2 - wt.get_width()//2, H//2 - 50))
            rt = info_font.render("R = new round   ESC = hub", True, WHITE)
            screen.blit(rt, (W//2 - rt.get_width()//2, H//2 + 24))

        pygame.display.flip()
