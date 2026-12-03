import pygame
import random
import math
import colorsys

pygame.init()
W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Soap Bubbles")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 28)


def make_bubble(r):
    size = r * 2 + 6
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    cx = cy = size / 2
    offset = random.uniform(0, 1)
    tilt = random.uniform(0, math.pi)

    for y in range(size):
        for x in range(size):
            dx, dy = x - cx, y - cy
            d = math.sqrt(dx * dx + dy * dy) / r
            if d > 1.0:
                continue

            ang = math.atan2(dy, dx)
            rim = d ** 7                      # strong only near the edge

            # rainbow colour changes with angle and distance (thin film look)
            hue = (ang / (2 * math.pi) + d * 0.5 + offset) % 1
            red, green, blue = [int(v * 255) for v in colorsys.hsv_to_rgb(hue, 0.65, 1)]

            # colours show more on two opposite sides, like real bubbles
            side = 0.35 + 0.65 * abs(math.cos(ang - tilt))

            alpha = 6 + 170 * rim * side      # clear in the middle
            if d > 0.97:                      # smooth outer edge
                alpha *= (1.0 - d) / 0.03

            s.set_at((x, y), (red, green, blue, int(max(0, min(255, alpha)))))

    # soft white reflections
    pygame.draw.ellipse(
        s, (255, 255, 255, 170),
        (int(cx - r * 0.62), int(cy - r * 0.62), int(r * 0.42), int(r * 0.2)),
    )
    pygame.draw.circle(
        s, (255, 255, 255, 110),
        (int(cx + r * 0.5), int(cy + r * 0.5)), max(2, r // 9),
    )
    return s


bubbles = []


def spawn(pos, count=6):
    for _ in range(count):
        r = random.randint(15, 50)
        bubbles.append(
            {
                "img": make_bubble(r),
                "r": r,
                "x": pos[0] + random.randint(-40, 40),
                "y": pos[1] + random.randint(-20, 20),
                "speed": random.uniform(0.4, 1.4),
                "sway": random.uniform(0.2, 0.8),
                "phase": random.uniform(0, 6.28),
            }
        )


# start with some bubbles so you can see it working
spawn((W // 2, H - 100), 8)

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            spawn(e.pos)

    screen.fill((0, 0, 0))  # black background

    for b in bubbles:
        b["phase"] += 0.03
        b["x"] += math.sin(b["phase"]) * b["sway"]   # float side to side
        b["y"] -= b["speed"]                         # float up
        screen.blit(b["img"], (b["x"] - b["r"], b["y"] - b["r"]))

    bubbles = [b for b in bubbles if b["y"] > -b["r"] * 2]

    text = font.render("Click anywhere to make bubbles", True, (120, 120, 120))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()