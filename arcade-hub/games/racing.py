"""Racing — called by main hub via run(screen, clock)."""
import pygame
import sys
import math

W, H = 1100, 700

BG     = (10, 22, 10)
GRASS  = (20, 50, 20)
ASPHALT= (30, 30, 48)
WHITE  = (224, 224, 240)
GOLD   = (255, 215,   0)
RED    = (255,  45,  85)
BLUE   = (  0, 170, 255)
DIM    = ( 60,  60,  90)
BLACK  = (  5,   5,  12)

try:
    hud_font  = pygame.font.SysFont("impact", 28)
    msg_font  = pygame.font.SysFont("impact", 72)
    info_font = pygame.font.SysFont("couriernew", 13)
    cd_font   = pygame.font.SysFont("impact", 120)
except:
    hud_font  = pygame.font.Font(None, 30)
    msg_font  = pygame.font.Font(None, 72)
    info_font = pygame.font.Font(None, 18)
    cd_font   = pygame.font.Font(None, 120)

WALLS = [
    # border
    pygame.Rect(0,   0,   W,   44),
    pygame.Rect(0,   H-44, W,  44),
    pygame.Rect(0,   0,   44,  H),
    pygame.Rect(W-44,0,   44,  H),
    # inner obstacles
    pygame.Rect(180, 170,  90, 360),
    pygame.Rect(460,  90, 180,  90),
    pygame.Rect(460, 520, 180,  90),
    pygame.Rect(830, 170,  90, 360),
    pygame.Rect(640, 310, 130,  90),
]

CHECKPOINTS = [
    pygame.Rect( 90, 370, 90,  8),
    pygame.Rect(548,  90,  8, 90),
    pygame.Rect(990, 360, 90,  8),
    pygame.Rect(548, 540,  8, 90),
]

FINISH = pygame.Rect(44, 250, 8, 150)
TOTAL_LAPS = 3


class Car:
    def __init__(self, x, y, color, name):
        self.x, self.y = float(x), float(y)
        self.color = color
        self.name = name
        self.w, self.h = 28, 46
        self.angle = 0.0
        self.speed = 0.0
        self.max_spd = 7.0
        self.accel = 0.18
        self.friction = 0.94
        self.turn_spd = 4.5
        self.lap = 0
        self.cp = 0
        self.finished = False

    def move(self, keys, up, dn, lt, rt):
        if keys[up]: self.speed += self.accel
        if keys[dn]: self.speed -= self.accel
        self.speed *= self.friction
        self.speed = max(-self.max_spd * 0.5, min(self.max_spd, self.speed))
        if abs(self.speed) > 0.15:
            fac = self.speed / self.max_spd
            if keys[lt]: self.angle += self.turn_spd * fac
            if keys[rt]: self.angle -= self.turn_spd * fac
        rad = math.radians(self.angle)
        self.x += math.sin(rad) * self.speed
        self.y += math.cos(rad) * self.speed
        self.x = max(22, min(W - 22, self.x))
        self.y = max(22, min(H - 22, self.y))

    def get_rect(self):
        cos_a = abs(math.cos(math.radians(self.angle)))
        sin_a = abs(math.sin(math.radians(self.angle)))
        rw = self.w * cos_a + self.h * sin_a
        rh = self.w * sin_a + self.h * cos_a
        return pygame.Rect(self.x - rw/2, self.y - rh/2, rw, rh)

    def bounce_walls(self):
        for wall in WALLS:
            if self.get_rect().colliderect(wall):
                self.speed *= -0.45
                rad = math.radians(self.angle)
                self.x -= math.sin(rad) * 6
                self.y -= math.cos(rad) * 6

    def check_cps(self):
        for i, cp in enumerate(CHECKPOINTS):
            if self.get_rect().colliderect(cp) and self.cp == i:
                self.cp = (i + 1) % len(CHECKPOINTS)
                if self.cp == 0:
                    self.lap += 1

    def check_finish(self):
        if self.get_rect().colliderect(FINISH) and self.cp == 0 and self.lap >= TOTAL_LAPS:
            self.finished = True

    def draw(self, surface):
        rad = math.radians(self.angle)
        cos_a = math.cos(rad)
        sin_a = math.sin(rad)
        hw, hh = self.w / 2, self.h / 2
        pts = [
            (self.x + hw*sin_a - hh*cos_a, self.y + hw*cos_a + hh*sin_a),
            (self.x - hw*sin_a - hh*cos_a, self.y - hw*cos_a + hh*sin_a),
            (self.x - hw*sin_a + hh*cos_a, self.y - hw*cos_a - hh*sin_a),
            (self.x + hw*sin_a + hh*cos_a, self.y + hw*cos_a - hh*sin_a),
        ]
        # glow
        gs = pygame.Surface((self.w*2+20, self.h*2+20), pygame.SRCALPHA)
        r,g,b = self.color
        pygame.draw.polygon(gs, (r,g,b,40), [
            (p[0]-self.x+self.w+10, p[1]-self.y+self.h+10) for p in pts])
        surface.blit(gs, (self.x-self.w-10, self.y-self.h-10))

        pygame.draw.polygon(surface, self.color, pts)
        pygame.draw.polygon(surface, BLACK, pts, 2)

        # windshield (front stripe)
        front_mid = ((pts[2][0]+pts[3][0])/2, (pts[2][1]+pts[3][1])/2)
        back_mid  = ((pts[0][0]+pts[1][0])/2, (pts[0][1]+pts[1][1])/2)
        fw_pts = [
            (pts[2][0]*0.6 + back_mid[0]*0.4, pts[2][1]*0.6 + back_mid[1]*0.4),
            (pts[3][0]*0.6 + back_mid[0]*0.4, pts[3][1]*0.6 + back_mid[1]*0.4),
            (pts[3][0]*0.3 + back_mid[0]*0.7, pts[3][1]*0.3 + back_mid[1]*0.7),
            (pts[2][0]*0.3 + back_mid[0]*0.7, pts[2][1]*0.3 + back_mid[1]*0.7),
        ]
        pygame.draw.polygon(surface, (150,220,255,180), fw_pts)

        nm = info_font.render(self.name, True, WHITE)
        surface.blit(nm, (int(self.x) - nm.get_width()//2, int(self.y) - 42))


def draw_track(surface):
    surface.fill(BG)
    # grass infield
    pygame.draw.rect(surface, GRASS, (44, 44, W-88, H-88))
    # asphalt track
    pygame.draw.rect(surface, ASPHALT, (44, 44, W-88, H-88))
    # outer grass strip is BG color (already filled)

    # walls
    for wall in WALLS:
        pygame.draw.rect(surface, BLACK, wall)
        inner = wall.inflate(-4,-4)
        pygame.draw.rect(surface, (20,20,36), inner)

    # checkpoints (faint)
    for cp in CHECKPOINTS:
        s = pygame.Surface((cp.w, cp.h), pygame.SRCALPHA)
        s.fill((180,180,180,50))
        surface.blit(s, (cp.x, cp.y))

    # finish line checker
    sq = 18
    for i in range(FINISH.h // sq):
        col = WHITE if i % 2 == 0 else BLACK
        pygame.draw.rect(surface, col, (FINISH.x, FINISH.y + i*sq, FINISH.w, sq))


def run(screen, clock):
    pygame.display.set_mode((W, H))
    pygame.display.set_caption("Turbo Racing  |  ESC = Hub")

    def new_cars():
        return Car(90, 280, RED, "Red"), Car(90, 420, BLUE, "Blue")

    red, blue = new_cars()
    game_over = False
    winner_text = ""
    started = False
    countdown = 3.0

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if event.key == pygame.K_r:
                    red, blue = new_cars()
                    game_over = False
                    winner_text = ""
                    started = False
                    countdown = 3.0

        keys = pygame.key.get_pressed()

        if not started:
            countdown -= dt
            if countdown <= 0:
                started = True
        elif not game_over:
            red.move(keys,  pygame.K_w,  pygame.K_s,    pygame.K_a,    pygame.K_d)
            blue.move(keys, pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT)
            red.bounce_walls(); blue.bounce_walls()
            red.check_cps();    blue.check_cps()
            red.check_finish(); blue.check_finish()
            if red.finished:
                game_over = True; winner_text = "RED  WINS!"
            elif blue.finished:
                game_over = True; winner_text = "BLUE  WINS!"

        # ── Draw ──
        draw_track(screen)
        red.draw(screen)
        blue.draw(screen)

        # lap HUD
        rl = hud_font.render(f"RED   LAP {red.lap}/{TOTAL_LAPS}", True, RED)
        bl = hud_font.render(f"BLUE  LAP {blue.lap}/{TOTAL_LAPS}", True, BLUE)
        screen.blit(rl, (60, 50))
        screen.blit(bl, (60, 80))

        hint = info_font.render("WASD / ARROWS   R=restart   ESC=hub", True, DIM)
        screen.blit(hint, (W//2 - hint.get_width()//2, H - 20))

        if not started:
            cd_txt = cd_font.render(str(max(1, int(countdown)+1)), True, GOLD)
            screen.blit(cd_txt, (W//2 - cd_txt.get_width()//2, H//2 - 70))
            go = info_font.render("GET READY", True, WHITE)
            screen.blit(go, (W//2 - go.get_width()//2, H//2 + 60))

        if game_over:
            ov = pygame.Surface((W, H), pygame.SRCALPHA)
            ov.fill((0,0,0,150))
            screen.blit(ov, (0,0))
            wt = msg_font.render(winner_text, True, GOLD)
            screen.blit(wt, (W//2 - wt.get_width()//2, H//2 - 50))
            rt = info_font.render("R = restart   ESC = hub", True, WHITE)
            screen.blit(rt, (W//2 - rt.get_width()//2, H//2 + 28))

        pygame.display.flip()
