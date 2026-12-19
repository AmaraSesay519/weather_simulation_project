import random
import math
import pygame

# Weather Simulation using Pygame
# Controls: 1=Rain, 2=Snow, 3=Storm, arrows=wind,
# +/-=particle intensity, SPACE=pause, R=reset, ESC=quit.

pygame.init()
WIDTH, HEIGHT = 1000, 650
GROUND_Y = 555
FPS_LIMIT = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Weather Simulation - Pygame")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 20)
small_font = pygame.font.SysFont("arial", 15)

SKY_TOP = (22, 35, 65)
SKY_BOTTOM = (105, 137, 165)
GROUND = (65, 73, 78)

weather = "RAIN"
paused = False
wind = 0.7
intensity = 1.0
particles = []
puddles = []
snow_heights = [0.0] * 100
wetness = 0.0
lightning_timer = 0
lightning_flash = 0
last_lightning = 0
rain_hits = 0
snow_hits = 0

def draw_gradient(surface):
    for y in range(HEIGHT):
        t = y / HEIGHT
        color = tuple(int(SKY_TOP[i] * (1-t) + SKY_BOTTOM[i] * t) for i in range(3))
        pygame.draw.line(surface, color, (0, y), (WIDTH, y))

def make_particle(kind):
    x = random.uniform(0, WIDTH)
    y = random.uniform(-HEIGHT, 0)
    if kind == "rain":
        return {"kind": kind, "x": x, "y": y,
                "speed": random.uniform(8, 14), "size": random.randint(10, 19)}
    return {"kind": kind, "x": x, "y": y,
            "speed": random.uniform(1.0, 2.8), "size": random.randint(2, 5),
            "phase": random.uniform(0, math.tau)}

def target_particle_count():
    base_count = int(170 * intensity)
    if weather == "RAIN":
        return base_count
    if weather == "SNOW":
        return int(base_count * 0.75)
    return int(base_count * 1.15)

def reset_environment():
    global particles, puddles, snow_heights, wetness, rain_hits, snow_hits
    particles = []
    puddles = []
    snow_heights = [0.0] * 100
    wetness = 0.0
    rain_hits = 0
    snow_hits = 0

def update_particles(dt):
    global wetness, rain_hits, snow_hits
    kind = "snow" if weather == "SNOW" else "rain"
    wanted = target_particle_count()
    while len(particles) < wanted:
        particles.append(make_particle(kind))
    while len(particles) > wanted:
        particles.pop()

    for p in particles:
        p["x"] += wind * (0.65 if p["kind"] == "snow" else 0.35)
        if p["kind"] == "rain":
            p["x"] += wind * 1.4
            p["y"] += p["speed"]
            if p["y"] >= GROUND_Y:
                if weather in ("RAIN", "STORM"):
                    wetness = min(1.0, wetness + 0.003)
                    rain_hits += 1
                    if random.random() < 0.08:
                        puddles.append([p["x"], GROUND_Y + 3, random.uniform(3, 8)])
                p["x"] = random.uniform(0, WIDTH)
                p["y"] = random.uniform(-80, -5)
        else:
            p["phase"] += 0.035
            p["x"] += math.sin(p["phase"]) * 0.8
            p["y"] += p["speed"]
            if p["y"] >= GROUND_Y - 2:
                idx = max(0, min(99, int(p["x"] / WIDTH * 100)))
                snow_heights[idx] = min(35, snow_heights[idx] + 0.15)
                snow_hits += 1
                p["x"] = random.uniform(0, WIDTH)
                p["y"] = random.uniform(-80, -5)

        if p["x"] < -10:
            p["x"] = WIDTH + 5
        elif p["x"] > WIDTH + 10:
            p["x"] = -5

    for puddle in puddles:
        puddle[2] += 0.012
    puddles[:] = [p for p in puddles if p[2] < 35]

    # Slowly dry wet ground when rain is not active.
    if weather == "SNOW":
        wetness = max(0.0, wetness - 0.0008)

def draw_clouds():
    cloud_color = (43, 52, 70)
    for cx, cy in [(150, 105), (430, 75), (730, 120), (900, 85)]:
        pygame.draw.circle(screen, cloud_color, (cx, cy), 35)
        pygame.draw.circle(screen, cloud_color, (cx+35, cy+8), 29)
        pygame.draw.circle(screen, cloud_color, (cx-35, cy+12), 27)
        pygame.draw.rect(screen, cloud_color, (cx-40, cy+5, 80, 28))

def draw_environment():
    global wetness
    pygame.draw.rect(screen, GROUND, (0, GROUND_Y, WIDTH, HEIGHT-GROUND_Y))
    if wetness > 0:
        overlay = pygame.Surface((WIDTH, HEIGHT-GROUND_Y), pygame.SRCALPHA)
        overlay.fill((35, 90, 125, int(95 * wetness)))
        screen.blit(overlay, (0, GROUND_Y))
        # Reflective wet streaks
        for x in range(25, WIDTH, 95):
            pygame.draw.line(screen, (120, 165, 185), (x, GROUND_Y+18),
                             (x+45, GROUND_Y+18), 2)
    if weather == "SNOW":
        points = [(0, GROUND_Y - snow_heights[0])]
        for i, h in enumerate(snow_heights):
            points.append((int(i * WIDTH / 99), int(GROUND_Y - h)))
        points.extend([(WIDTH, GROUND_Y), (0, GROUND_Y)])
        pygame.draw.polygon(screen, (235, 242, 250), points)
    for x, y, radius in puddles:
        pygame.draw.ellipse(screen, (55, 112, 145),
                            (int(x-radius*1.5), int(y-radius/2),
                             int(radius*3), int(radius)))
        pygame.draw.arc(screen, (165, 205, 220),
                        (int(x-radius*1.2), int(y-radius/2),
                         int(radius*2.4), int(radius)),
                        0, math.pi, 2)

def draw_particles():
    for p in particles:
        if p["kind"] == "rain":
            end_x = int(p["x"] - wind * 2)
            pygame.draw.line(screen, (185, 215, 235),
                             (int(p["x"]), int(p["y"])),
                             (end_x, int(p["y"] - p["size"])), 2)
        else:
            pygame.draw.circle(screen, (250, 252, 255),
                               (int(p["x"]), int(p["y"])), p["size"])

def trigger_lightning():
    global lightning_timer, lightning_flash, last_lightning
    now = pygame.time.get_ticks()
    if weather == "STORM" and now - last_lightning > random.randint(2500, 6000):
        lightning_timer = 120
        lightning_flash = 1
        last_lightning = now
    if lightning_timer > 0:
        points = [(random.randint(650, 850), 70),
                  (random.randint(680, 820), 145),
                  (random.randint(640, 810), 190),
                  (random.randint(690, 830), 250)]
        pygame.draw.lines(screen, (255, 255, 210), False, points, 5)
        lightning_timer -= 1
        flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        flash.fill((220, 230, 255, 45))
        screen.blit(flash, (0, 0))

def draw_hud(fps):
    panel = pygame.Surface((WIDTH, 75), pygame.SRCALPHA)
    panel.fill((8, 15, 30, 190))
    screen.blit(panel, (0, 0))
    title = font.render(f"WEATHER: {weather}   |   Wind: {wind:+.1f}   |   Intensity: {intensity:.1f}", True, (255,255,255))
    stats = small_font.render(
        f"Particles: {len(particles)}   FPS: {fps:.0f}   Wetness: {wetness:.2f}   "
        f"Rain impacts: {rain_hits}   Snow impacts: {snow_hits}", True, (220,230,240))
    controls = small_font.render(
        "1 Rain  2 Snow  3 Storm  |  Left/Right: wind  |  +/-: intensity  |  SPACE: pause  |  R: reset  |  ESC: quit",
        True, (220,230,240))
    screen.blit(title, (18, 8))
    screen.blit(stats, (18, 34))
    screen.blit(controls, (18, 57))

running = True
while running:
    dt = clock.tick(FPS_LIMIT) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_1:
                weather = "RAIN"
                reset_environment()
            elif event.key == pygame.K_2:
                weather = "SNOW"
                reset_environment()
            elif event.key == pygame.K_3:
                weather = "STORM"
                reset_environment()
            elif event.key == pygame.K_LEFT:
                wind = max(-4.0, wind - 0.3)
            elif event.key == pygame.K_RIGHT:
                wind = min(4.0, wind + 0.3)
            elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                intensity = min(2.5, intensity + 0.2)
            elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                intensity = max(0.3, intensity - 0.2)
            elif event.key == pygame.K_SPACE:
                paused = not paused
            elif event.key == pygame.K_r:
                reset_environment()

    if not paused:
        update_particles(dt)

    draw_gradient(screen)
    draw_clouds() 
    draw_environment()
    if not paused:
        draw_particles()
        trigger_lightning()
    else:
        paused_text = font.render("PAUSED", True, (255,255,255))
        screen.blit(paused_text, (WIDTH//2-45, HEIGHT//2))
    draw_hud(clock.get_fps())
    pygame.display.flip()

pygame.quit()
