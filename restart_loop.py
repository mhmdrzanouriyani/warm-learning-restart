import os
import platform
import random
import sys
import time

import pygame


def hacker_glitch_animation():
    pygame.init()
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    font_big = pygame.font.SysFont("consolas", 80, bold=True)
    font_small = pygame.font.SysFont("consolas", 40)

    chars = "abcdefghijklmnopqrstuvwxyz0123456789@#$%^&*()_+-=[]{}|;:,.<>/?~"
    columns = [random.randint(0, screen.get_width()) for _ in range(50)]
    start = time.time()
    w, h = screen.get_width(), screen.get_height()

    running = True
    while running and (time.time() - start) < 10:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))

        for i in range(len(columns)):
            x = columns[i]
            y = random.randint(0, h)
            surf = font_small.render(random.choice(chars), True, (0, 255, 0))
            screen.blit(surf, (x, y))
            columns[i] += 15
            if columns[i] > w:
                columns[i] = random.randint(-100, 0)

        shake = random.randint(-8, 8)
        color = random.choice([(255, 0, 0), (0, 255, 0), (255, 255, 0)])

        t1 = font_big.render("HAHAHA", True, color)
        screen.blit(t1, (w // 2 - t1.get_width() // 2 + shake, h // 2 - 150))

        t2 = font_big.render("SYSTEM IS BEING RESTARTED", True, (255, 0, 0))
        screen.blit(t2, (w // 2 - t2.get_width() // 2, h // 2 - 50))

        t3 = font_small.render("YOU HAVE BEEN HACKED", True, (200, 0, 0))
        screen.blit(t3, (w // 2 - t3.get_width() // 2, h // 2 + 80))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


def restart_pc():
    system = platform.system()
    print("Showing hacker animation...")

    try:
        hacker_glitch_animation()
    except Exception:
        print("Animation failed, restarting anyway...")

    print("Restarting PC now...")

    if system == "Windows":
        os.system("shutdown /r /t 0")
    elif system == "Linux":
        os.system("sudo reboot")
    elif system == "Darwin":
        os.system("sudo shutdown -r now")
    else:
        print("Unsupported OS!")
        sys.exit()


if __name__ == "__main__":
    while True:
        restart_pc()
        time.sleep(120)
