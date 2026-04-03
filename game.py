# game.py
import os
import random
import pygame
import settings


class Game:
    STATE_START = "start"
    STATE_PLAYING = "playing"
    STATE_PAUSED = "paused"
    STATE_GAME_OVER = "game_over"

    def __init__(self):
        pygame.init()
        try:
            pygame.mixer.init()
            self.audio_ok = True
        except Exception:
            self.audio_ok = False

        self.screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
        pygame.display.set_caption(settings.TITLE)
        self.clock = pygame.time.Clock()

        self.font_big = pygame.font.SysFont("simhei", 48)
        self.font_mid = pygame.font.SysFont("simhei", 30)
        self.font_small = pygame.font.SysFont("simhei", 22)

        self.add_enemy_event = pygame.USEREVENT + 1
        pygame.time.set_timer(self.add_enemy_event, settings.ENEMY_SPAWN_MS)

        # 资源
        self.bg_img = self.load_image(settings.BG_IMAGE, (settings.WIDTH, settings.HEIGHT))
        self.player_img = self.load_image(settings.PLAYER_IMAGE, (settings.PLAYER_W, settings.PLAYER_H))
        self.enemy_img = self.load_image(settings.ENEMY_IMAGE, (settings.ENEMY_W, settings.ENEMY_H))
        self.hit_sound = self.load_sound(settings.HIT_SOUND)
        self.load_and_play_bgm(settings.BGM_SOUND)

        self.high_score = self.load_high_score()

        self.running = True
        self.state = self.STATE_START
        self.reset_game_data()

        # ---------- 按钮区域 ----------
        # 开始按钮（开始界面）
        self.start_btn = pygame.Rect(settings.WIDTH // 2 - 90, 360, 180, 55)
        # 暂停按钮（游戏中右上角）
        self.pause_btn = pygame.Rect(settings.WIDTH - 130, 15, 110, 40)
        # 继续按钮（暂停界面中间）
        self.resume_btn = pygame.Rect(settings.WIDTH // 2 - 90, settings.HEIGHT // 2 + 40, 180, 55)
        # 重开按钮（结束界面中间）
        self.restart_btn = pygame.Rect(settings.WIDTH // 2 - 90, 430, 180, 55)

    # ---------- 资源 ----------
    def load_image(self, path, size):
        try:
            img = pygame.image.load(path).convert_alpha()
            return pygame.transform.smoothscale(img, size)
        except Exception:
            return None

    def load_sound(self, path):
        if not self.audio_ok:
            return None
        try:
            return pygame.mixer.Sound(path)
        except Exception:
            return None

    def load_and_play_bgm(self, path):
        if not self.audio_ok:
            return
        try:
            if os.path.exists(path):
                pygame.mixer.music.load(path)
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1)
        except Exception:
            pass

    # ---------- 分数 ----------
    def load_high_score(self):
        try:
            if not os.path.exists(settings.HIGH_SCORE_FILE):
                with open(settings.HIGH_SCORE_FILE, "w", encoding="utf-8") as f:
                    f.write("0")
                return 0
            with open(settings.HIGH_SCORE_FILE, "r", encoding="utf-8") as f:
                return int(f.read().strip() or 0)
        except Exception:
            return 0

    def save_high_score(self):
        try:
            with open(settings.HIGH_SCORE_FILE, "w", encoding="utf-8") as f:
                f.write(str(self.high_score))
        except Exception:
            pass

    # ---------- 游戏流程 ----------
    def reset_game_data(self):
        self.player_x = settings.WIDTH // 2 - settings.PLAYER_W // 2
        self.player_y = settings.HEIGHT - settings.PLAYER_H - 20
        self.player_rect = pygame.Rect(self.player_x, self.player_y, settings.PLAYER_W, settings.PLAYER_H)
        self.enemies = []
        self.score = 0
        self.enemy_speed = settings.BASE_ENEMY_SPEED

    def start_game(self):
        self.reset_game_data()
        self.state = self.STATE_PLAYING

    def toggle_pause(self):
        if self.state == self.STATE_PLAYING:
            self.state = self.STATE_PAUSED
        elif self.state == self.STATE_PAUSED:
            self.state = self.STATE_PLAYING

    def do_game_over(self):
        self.state = self.STATE_GAME_OVER
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        if self.hit_sound:
            self.hit_sound.play()

    # ---------- 事件 ----------
    def handle_mouse_click(self, pos):
        if self.state == self.STATE_START:
            if self.start_btn.collidepoint(pos):
                self.start_game()

        elif self.state == self.STATE_PLAYING:
            if self.pause_btn.collidepoint(pos):
                self.toggle_pause()

        elif self.state == self.STATE_PAUSED:
            if self.resume_btn.collidepoint(pos):
                self.toggle_pause()

        elif self.state == self.STATE_GAME_OVER:
            if self.restart_btn.collidepoint(pos):
                self.start_game()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == self.add_enemy_event and self.state == self.STATE_PLAYING:
                ex = random.randint(0, settings.WIDTH - settings.ENEMY_W)
                self.enemies.append(pygame.Rect(ex, -settings.ENEMY_H, settings.ENEMY_W, settings.ENEMY_H))

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_mouse_click(event.pos)

            # 空格仍可开始（可留可删）
            if event.type == pygame.KEYDOWN:
                if self.state == self.STATE_START and event.key == pygame.K_SPACE:
                    self.start_game()

    def update(self):
        if self.state != self.STATE_PLAYING:
            return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.player_x -= settings.PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.player_x += settings.PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.player_y -= settings.PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.player_y += settings.PLAYER_SPEED

        self.player_x = max(0, min(settings.WIDTH - settings.PLAYER_W, self.player_x))
        self.player_y = max(0, min(settings.HEIGHT - settings.PLAYER_H, self.player_y))
        self.player_rect.topleft = (self.player_x, self.player_y)

        for e in self.enemies:
            e.y += self.enemy_speed

        remain = []
        for e in self.enemies:
            if e.y > settings.HEIGHT:
                self.score += 1
            else:
                remain.append(e)
        self.enemies = remain

        self.enemy_speed = settings.BASE_ENEMY_SPEED + self.score // 10

        for e in self.enemies:
            if self.player_rect.colliderect(e):
                self.do_game_over()
                break

    # ---------- 绘制 ----------
    def draw_bg(self):
        if self.bg_img:
            self.screen.blit(self.bg_img, (0, 0))
        else:
            self.screen.fill((230, 230, 230))

    def draw_button(self, rect, text, color=(80, 200, 120), text_color=(255, 255, 255)):
        pygame.draw.rect(self.screen, color, rect, border_radius=10)
        pygame.draw.rect(self.screen, (30, 30, 30), rect, width=2, border_radius=10)
        txt = self.font_small.render(text, True, text_color)
        t_rect = txt.get_rect(center=rect.center)
        self.screen.blit(txt, t_rect)

    def draw_player(self):
        if self.player_img:
            self.screen.blit(self.player_img, self.player_rect)
        else:
            pygame.draw.rect(self.screen, (50, 120, 255), self.player_rect, border_radius=8)

    def draw_enemy(self, rect):
        if self.enemy_img:
            self.screen.blit(self.enemy_img, rect)
        else:
            pygame.draw.rect(self.screen, (255, 80, 80), rect, border_radius=6)

    def draw_text_center(self, text, font, y, color=(0, 0, 0)):
        s = font.render(text, True, color)
        r = s.get_rect(center=(settings.WIDTH // 2, y))
        self.screen.blit(s, r)

    def draw_hud(self):
        s1 = self.font_small.render(f"分数: {self.score}", True, (0, 0, 0))
        s2 = self.font_small.render(f"最高分: {self.high_score}", True, (0, 0, 0))
        self.screen.blit(s1, (20, 18))
        self.screen.blit(s2, (20, 44))

        # 游戏中显示暂停按钮
        if self.state == self.STATE_PLAYING:
            self.draw_button(self.pause_btn, "暂停", color=(255, 180, 60), text_color=(20, 20, 20))

    def draw_start(self):
        self.draw_bg()
        self.draw_text_center("躲避方块", self.font_big, 240)
        self.draw_text_center("点击按钮开始游戏", self.font_small, 300)
        self.draw_button(self.start_btn, "开始游戏")
        self.draw_text_center("移动: 方向键 / WASD", self.font_small, 450)
        self.draw_text_center(f"最高分: {self.high_score}", self.font_small, 485, color=(180, 120, 0))

    def draw_playing(self):
        self.draw_bg()
        self.draw_player()
        for e in self.enemies:
            self.draw_enemy(e)
        self.draw_hud()

    def draw_paused(self):
        self.draw_playing()
        overlay = pygame.Surface((settings.WIDTH, settings.HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))
        self.draw_text_center("游戏暂停", self.font_big, settings.HEIGHT // 2 - 30, color=(255, 255, 255))
        self.draw_button(self.resume_btn, "继续游戏")

    def draw_game_over(self):
        self.draw_playing()
        overlay = pygame.Surface((settings.WIDTH, settings.HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        self.draw_text_center("游戏结束", self.font_big, 280, color=(255, 100, 100))
        self.draw_text_center(f"本局得分: {self.score}", self.font_mid, 340, color=(255, 255, 255))
        self.draw_text_center(f"最高分: {self.high_score}", self.font_mid, 380, color=(255, 220, 80))
        self.draw_button(self.restart_btn, "重新开始")

    def draw(self):
        if self.state == self.STATE_START:
            self.draw_start()
        elif self.state == self.STATE_PLAYING:
            self.draw_playing()
        elif self.state == self.STATE_PAUSED:
            self.draw_paused()
        elif self.state == self.STATE_GAME_OVER:
            self.draw_game_over()
        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(settings.FPS)
            self.handle_events()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                self.running = False

            self.update()
            self.draw()

        pygame.quit()
