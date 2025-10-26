import pygame
import math
import random
import os
import sys

# -------------------- Config --------------------
WIDTH, HEIGHT = 1000, 650
FPS = 60

DARK_GRAY_BG = (80, 80, 80)
GRID_COLOR = (0, 0, 0)
PLAYER_TOP = (240, 209, 177)
PLAYER_BOTTOM = (0, 0, 0)
EYE_WHITE = (255, 255, 255)
EYE_BLACK = (15, 15, 15)
HEALTH_BG = (40, 40, 40)
HEALTH_FG = (220, 60, 60)
BULLET_COLOR = (230, 230, 60)
UI_TEXT = (20, 20, 20)
BTN_BG = (50, 50, 50)
BTN_FG = (230, 230, 230)
BLACK = (0, 0, 0)
BOMBA_COLOR_A = (200, 50, 50)
BOMBA_COLOR_B = (30, 30, 30)
MOLE_BROWN = (139, 69, 19)

TOTAL_LEVELS = 20
WAVES_PER_LEVEL = 3
BASE_ZOMBIES_LEVEL1 = 6
ZOMBIES_PER_LEVEL_INCREMENT = 1
SPAWN_MARGIN = 40

PLAYER_SPEED = 3.5
PLAYER_RADIUS = 22
PLAYER_MAX_HP = 100

BASE_PUNCH_RADIUS = 90
BASE_PUNCH_DAMAGE = 0.6
PUNCH_COOLDOWN = 0.35

AK47_MAG_CAPACITY = 40
AK47_DAMAGE = 1.0
AK47_RANGE = 900
AK47_BULLET_SPEED = 9

SHOTGUN_MAG_CAPACITY = 8
SHOTGUN_PELLETS = 5
SHOTGUN_DAMAGE_PER_PELLET = 1.5
SHOTGUN_RANGE = 300
SHOTGUN_PELLET_SPEED = 7.5
SHOTGUN_SPREAD_DEG = 15

RELOAD_TIME = 1.5
RELOAD_MSG_COLOR = (30, 30, 30)

PRICE_AK47 = 300
PRICE_AK47_AMMO = 100
PRICE_SHOTGUN = 500
PRICE_SHOTGUN_AMMO = 125
PRICE_GLOVES = 250

BASE_ZOMBIE_HP = 4
ZOMBIE_DAMAGE = 1
ZOMBIE_SPEED = 1.4

TANK_HP = 16
TANK_SPEED = 0.6
TANK_DAMAGE = 4
TANK_COOLDOWN = 1.5

GHOST_HP = 4
GHOST_SPEED = 1.6
GHOST_DAMAGE = 1
GHOST_VISIBLE_TIME = 2.0
GHOST_INVISIBLE_TIME = 2.0

GUNNER_HP = 5
GUNNER_SPEED = 1.2
GUNNER_DAMAGE = 1.0
GUNNER_SHOOT_COOLDOWN = 1.0
GUNNER_RANGE = 500
GUNNER_BULLET_SPEED = 8

BOMBER_HP = 5
BOMBER_SPEED = 1.0
BOMBER_DAMAGE_CONTACT = 1
BOMBER_THROW_RANGE = 280
BOMBER_FUSE_TIME = 2.0
BOMB_BLAST_DAMAGE = 40
BOMB_BLAST_RADIUS = 90
BOMB_TRAVEL_SPEED = 12

MOLE_HP = 6
MOLE_SPEED = 1.3
MOLE_DAMAGE = 2
MOLE_TUNNEL_TIME = 3.0
MOLE_DISTANCE_THRESHOLD = 350

HEALTH_ORB_CHANCE = 0.10
HEALTH_ORB_HEAL = 25

SAVE_FILE = "zombi_money.txt"
INTERMISSION_TIME = 5.0

# -------------------- Init --------------------
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 18)
font_sm = pygame.font.SysFont("arial", 14)
bigfont = pygame.font.SysFont("arial", 28)
titlefont = pygame.font.SysFont("arial", 42, bold=True)
smallfont = pygame.font.SysFont("arial", 15)

# -------------------- Localization --------------------
LANG_TR = {
    "title": "Zombi KilleR",
    "menu_money": "Para: {money}",
    "play": "Oyna",
    "shop": "Market",
    "info": "Zombi Türleri",
    "quit": "Çıkış",
    "lang_tr": "Türkçe",
    "lang_en": "English",
    "level_wave": "Seviye {level} - Dalga {wave}",
    "intermission_msg": "Dalga bitti! Sonraki dalga: {sec} sn",
    "intermission_tip": "Dinlenme: Silahlar kapalı. R ile mermi değiştir.",
    "market_title": "Market",
    "market_money": "Para: {money}",
    "market_tip": "2: Silah modu | TAB: AK/Pompalı değiştir | R: Reload",
    "buy_ak": "AK-47 ({price})",
    "buy_shotgun": "Pompalı ({price})",
    "buy_ak_ammo": "AK-47 Mermi +40 ({price})",
    "buy_shot_ammo": "Pompalı Mermi +8 ({price})",
    "buy_gloves": "Demir Eldiven ({price})",
    "continue_next": "Devam (Sonraki Seviye)",
    "back_to_menu": "Menüye Dön",
    "mode": "Mod: {mode} | TAB: Silah Değiştir | R: Reload",
    "mode_punch": "Yumruk(1)",
    "mode_gun": "Silah(2)",
    "ammo": "AK: {akm}/{akr} | Pompalı: {sm}/{sr}",
    "money_hud": "Para: {money}",
    "level_hud": "Seviye: {level} | Dalga: {wave}/{maxwave}",
    "reloading": "Mermi değiştiriliyor...",
    "jugger_appears": "Jugger Knight ortaya çıktı!",
    "jugger_here": "Jugger Knight Burada!",
    "win": "Jugger Knight'ı yendin!",
    "story_unlocked": "Gerçek Hikaye açıldı!",
    "lose": "Kaybettin... Para korundu.",
    "esc_tip": "Menüye dönmek için ESC'ye bas.",
    "info_title": "Zombi Türleri",
    "info_prev": "Önceki",
    "info_next": "Sonraki",
    "real_story": "Gerçek Hikaye",
    "endo_name": "Endo",
    "endo_features_title": "Özellikler",
    "endo_story_title": "Hikaye",
    "story_next": "Sonraki Sayfa",
    "story_prev": "Önceki Sayfa",
}
LANG_EN = {
    "title": "Zombie KilleR",
    "menu_money": "Money: {money}",
    "play": "Play",
    "shop": "Shop",
    "info": "Zombie Types",
    "quit": "Quit",
    "lang_tr": "Turkish",
    "lang_en": "English",
    "level_wave": "Level {level} - Wave {wave}",
    "intermission_msg": "Wave done! Next wave in {sec} s",
    "intermission_tip": "Rest: Guns off. Press R to reload.",
    "market_title": "Shop",
    "market_money": "Money: {money}",
    "market_tip": "2: Gun mode | TAB: Toggle AK/Shotgun | R: Reload",
    "buy_ak": "AK-47 ({price})",
    "buy_shotgun": "Shotgun ({price})",
    "buy_ak_ammo": "AK-47 Ammo +40 ({price})",
    "buy_shot_ammo": "Shotgun Ammo +8 ({price})",
    "buy_gloves": "Iron Gloves ({price})",
    "continue_next": "Continue (Next Level)",
    "back_to_menu": "Back to Menu",
    "mode": "Mode: {mode} | TAB: Toggle Weapon | R: Reload",
    "mode_punch": "Punch(1)",
    "mode_gun": "Gun(2)",
    "ammo": "AK: {akm}/{akr} | Shotgun: {sm}/{sr}",
    "money_hud": "Money: {money}",
    "level_hud": "Level: {level} | Wave: {wave}/{maxwave}",
    "reloading": "Reloading...",
    "jugger_appears": "Jugger Knight has appeared!",
    "jugger_here": "Jugger Knight is here!",
    "win": "You defeated Jugger Knight!",
    "story_unlocked": "Real Story unlocked!",
    "lose": "You lost... Money saved.",
    "esc_tip": "Press ESC to return to menu.",
    "info_title": "Zombie Types",
    "info_prev": "Previous",
    "info_next": "Next",
    "real_story": "Real Story",
    "endo_name": "Endo",
    "endo_features_title": "Abilities",
    "endo_story_title": "Story",
    "story_next": "Next Page",
    "story_prev": "Previous Page",
}
current_lang = LANG_TR
def t(key, **kwargs):
    s = current_lang.get(key, key)
    return s.format(**kwargs) if kwargs else s

# -------------------- Utils --------------------
def load_money():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                return int(f.read().strip())
        except:
            return 0
    return 0

def save_money(m):
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            f.write(str(int(m)))
    except:
        pass

def draw_grid(surface, override_bg=None, grid_alpha=40):
    bg = override_bg if override_bg else DARK_GRAY_BG
    surface.fill(bg)
    grid_spacing = 40
    grid_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    alpha_color = (*GRID_COLOR, grid_alpha)
    for x in range(0, WIDTH, grid_spacing):
        pygame.draw.line(grid_surface, alpha_color, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, grid_spacing):
        pygame.draw.line(grid_surface, alpha_color, (0, y), (WIDTH, y))
    surface.blit(grid_surface, (0, 0))

def clamp(v, lo, hi): return max(lo, min(hi, v))

def vec_towards(src, dest, speed):
    dx, dy = dest[0]-src[0], dest[1]-src[1]
    dist = math.hypot(dx,dy)
    if dist==0: return 0,0
    return (dx/dist)*speed,(dy/dist)*speed

# -------------------- Entities --------------------
class HealthOrb:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.radius = 12
        self.alive = True
    def draw(self, surf):
        pygame.draw.circle(surf, (0,200,0), (int(self.x), int(self.y)), self.radius)
        pygame.draw.line(surf, (255,255,255), (int(self.x-5), int(self.y)), (int(self.x+5), int(self.y)), 2)
        pygame.draw.line(surf, (255,255,255), (int(self.x), int(self.y-5)), (int(self.x), int(self.y+5)), 2)

class Bullet:
    def __init__(self,x,y,target,speed,damage,max_range):
        self.x,self.y=x,y
        self.start_x,self.start_y=x,y
        self.vx,self.vy=vec_towards((x,y),target,speed)
        self.damage=damage
        self.alive=True
        self.range=max_range
    def update(self,dt):
        self.x+=self.vx; self.y+=self.vy
        if math.hypot(self.x-self.start_x,self.y-self.start_y)>self.range: self.alive=False
        if self.x<-10 or self.x>WIDTH+10 or self.y<-10 or self.y>HEIGHT+10: self.alive=False
    def draw(self,surf):
        pygame.draw.circle(surf,BULLET_COLOR,(int(self.x),int(self.y)),5)

class ShotgunPellet(Bullet):
    def __init__(self,x,y,target,speed,damage,max_range,angle_deg):
        dx,dy=target[0]-x,target[1]-y
        base_angle=math.atan2(dy,dx)
        angle=base_angle+math.radians(angle_deg)
        self.x,self.y=x,y
        self.start_x,self.start_y=x,y
        self.vx=math.cos(angle)*speed; self.vy=math.sin(angle)*speed
        self.damage=damage; self.alive=True; self.range=max_range
    def draw(self,surf):
        pygame.draw.circle(surf,(255,180,60),(int(self.x),int(self.y)),4)

class Bomb:
    def __init__(self, start, target):
        self.x,self.y = start
        self.tx,self.ty = target
        self.timer = None
        self.alive = True
        self.radius = 10
        self.speed = BOMB_TRAVEL_SPEED
        self.blink_phase = 0.0
    def update(self, dt):
        if self.timer is None:
            vx,vy = vec_towards((self.x,self.y),(self.tx,self.ty),self.speed)
            self.x += vx; self.y += vy
            if math.hypot(self.x-self.tx, self.y-self.ty) < 8:
                self.timer = BOMBER_FUSE_TIME
        else:
            self.timer -= dt
            self.blink_phase += dt*6
            if self.timer <= 0:
                self.alive = False
    def draw(self, surf):
        color = BOMBA_COLOR_A if int(self.blink_phase)%2==0 else BOMBA_COLOR_B
        pygame.draw.circle(surf, color, (int(self.x), int(self.y)), self.radius)
        if self.timer is not None:
            t = max(0, int(self.timer))
            txt = smallfont.render(str(t), True, (255,255,255))
            surf.blit(txt, (int(self.x - txt.get_width()//2), int(self.y - 20)))

# -------------------- Player --------------------
class Player:
    def __init__(self, starting_money=0):
        self.x,self.y=WIDTH//2,HEIGHT//2
        self.radius=PLAYER_RADIUS
        self.hp=self.max_hp=PLAYER_MAX_HP
        self.level=1
        self.mode="punch"
        self.has_ak47=False
        self.has_shotgun=False
        self.has_gloves=False
        self.active_gun="ak47"
        self.ak_mag=0; self.ak_reserve=0
        self.shot_mag=0; self.shot_reserve=0
        self.reloading=False; self.reload_timer=0
        self.can_shoot=True; self.shoot_cooldown=0.12; self.shoot_timer=0
        self.punch_timer=0
        self.money=starting_money
        self.reload_message_timer=0

    def punch_area(self):
        radius = BASE_PUNCH_RADIUS + (self.level-1)*3
        damage = BASE_PUNCH_DAMAGE + (self.level-1)*0.15
        if self.has_gloves:
            damage *= 1.5
        return radius, damage

    def switch_to_punch(self):
        if not self.reloading: self.mode="punch"

    def switch_to_gun(self):
        if not self.reloading and (self.has_ak47 or self.has_shotgun):
            self.mode="gun"
            if self.has_ak47 and not self.has_shotgun: self.active_gun="ak47"
            elif self.has_shotgun and not self.has_ak47: self.active_gun="shotgun"

    def toggle_gun(self):
        if self.has_ak47 and self.has_shotgun:
            self.active_gun = "shotgun" if self.active_gun=="ak47" else "ak47"

    def start_reload(self):
        if self.reloading: return
        started=False
        if self.active_gun=="ak47" and self.has_ak47 and self.ak_mag<AK47_MAG_CAPACITY and self.ak_reserve>0:
            self.reloading=True; self.reload_timer=RELOAD_TIME; started=True
        elif self.active_gun=="shotgun" and self.has_shotgun and self.shot_mag<SHOTGUN_MAG_CAPACITY and self.shot_reserve>0:
            self.reloading=True; self.reload_timer=RELOAD_TIME; started=True
        if started: self.reload_message_timer=RELOAD_TIME

    def update(self,dt,keys):
        vx=(keys[pygame.K_d]-keys[pygame.K_a])*PLAYER_SPEED
        vy=(keys[pygame.K_s]-keys[pygame.K_w])*PLAYER_SPEED
        self.x=clamp(self.x+vx,self.radius,WIDTH-self.radius)
        self.y=clamp(self.y+vy,self.radius,HEIGHT-self.radius)
        if self.punch_timer>0: self.punch_timer-=dt
        if self.shoot_timer>0:
            self.shoot_timer-=dt
            if self.shoot_timer<=0: self.can_shoot=True
        if self.reloading:
            self.reload_timer-=dt
            if self.reload_timer<=0:
                if self.active_gun=="ak47":
                    need=AK47_MAG_CAPACITY-self.ak_mag
                    take=min(need,self.ak_reserve)
                    self.ak_mag+=take; self.ak_reserve-=take
                else:
                    need=SHOTGUN_MAG_CAPACITY-self.shot_mag
                    take=min(need,self.shot_reserve)
                    self.shot_mag+=take; self.shot_reserve-=take
                self.reloading=False
        if self.reload_message_timer>0: self.reload_message_timer-=dt

    def draw(self,surf):
        pygame.draw.circle(surf,PLAYER_BOTTOM,(int(self.x),int(self.y)),self.radius)
        upper=pygame.Surface((self.radius*2+2,self.radius*2+2),pygame.SRCALPHA)
        pygame.draw.circle(upper,PLAYER_TOP,(self.radius+1,self.radius+1),self.radius)
        clip=upper.subsurface(pygame.Rect(0,0,self.radius*2+2,self.radius+1))
        surf.blit(clip,(self.x-self.radius-1,self.y-self.radius-1))
        pygame.draw.circle(surf,EYE_WHITE,(int(self.x-6),int(self.y-6)),3)
        pygame.draw.circle(surf,EYE_BLACK,(int(self.x+6),int(self.y-6)),3)
        Player.draw_health_bar(surf,(self.x,self.y-self.radius-12),self.hp,self.max_hp,40,5)

    @staticmethod
    def draw_health_bar(surf,pos,hp,max_hp,w,h):
        x,y=int(pos[0]-w/2),int(pos[1])
        pygame.draw.rect(surf,HEALTH_BG,(x,y,w,h),border_radius=2)
        fill=int(w*(hp/max_hp))
        pygame.draw.rect(surf,HEALTH_FG,(x,y,fill,h),border_radius=2)

# -------------------- Zombies --------------------
class Zombie:
    def __init__(self, kind, x, y):
        self.kind = kind
        self.x,self.y = x,y
        self.visible = True
        self.timer = 0.0
        self.radius = 18
        self.color = (40,160,40)
        self.speed = ZOMBIE_SPEED
        self.damage = ZOMBIE_DAMAGE
        self.hp = BASE_ZOMBIE_HP
        self.gunner_cooldown = 0.0
        self.bomber_cooldown = 0.0
        self.mole_tunneling = False
        self.mole_tunnel_timer = 0.0
        self.tank_attack_timer = 0.0

        if kind=="normal":
            self.color = (40,160,40); self.radius=18; self.hp=BASE_ZOMBIE_HP; self.speed=ZOMBIE_SPEED; self.damage=ZOMBIE_DAMAGE
        elif kind=="tank":
            self.color = (25,120,25); self.radius=20; self.hp=TANK_HP; self.speed=TANK_SPEED; self.damage=TANK_DAMAGE
        elif kind=="ghost":
            self.color = (60,200,60); self.radius=16; self.hp=GHOST_HP; self.speed=GHOST_SPEED; self.damage=GHOST_DAMAGE
        elif kind=="gunner":
            self.color = (120,120,120); self.radius=18; self.hp=GUNNER_HP; self.speed=GUNNER_SPEED; self.damage=GUNNER_DAMAGE
        elif kind=="bomber":
            self.color = (200,60,60); self.radius=18; self.hp=BOMBER_HP; self.speed=BOMBER_SPEED; self.damage=BOMBER_DAMAGE_CONTACT
        elif kind=="mole":
            self.color = MOLE_BROWN; self.radius=18; self.hp=MOLE_HP; self.speed=MOLE_SPEED; self.damage=MOLE_DAMAGE

    def update(self, dt, player_pos, bombs, enemy_bullets, zombies):
        if self.kind=="ghost":
            self.timer+=dt
            if self.visible and self.timer>=GHOST_VISIBLE_TIME: self.visible=False; self.timer=0
            elif not self.visible and self.timer>=GHOST_INVISIBLE_TIME: self.visible=True; self.timer=0

        if self.kind=="mole":
            dist = math.hypot(self.x-player_pos[0], self.y-player_pos[1])
            if not self.mole_tunneling and dist>MOLE_DISTANCE_THRESHOLD:
                self.mole_tunneling=True; self.mole_tunnel_timer=MOLE_TUNNEL_TIME
            if self.mole_tunneling:
                self.mole_tunnel_timer-=dt
                if self.mole_tunnel_timer<=0:
                    self.mole_tunneling=False
                    px,py = player_pos
                    angle = random.uniform(0, math.pi*2)
                    r = 60
                    self.x = clamp(px + math.cos(angle)*r, self.radius, WIDTH-self.radius)
                    self.y = clamp(py + math.sin(angle)*r, self.radius, HEIGHT-self.radius)
            else:
                vx,vy = vec_towards((self.x,self.y), player_pos, self.speed)
                self.x += vx; self.y += vy
        else:
            vx,vy = vec_towards((self.x,self.y), player_pos, self.speed)
            self.x += vx; self.y += vy

        if self.kind=="gunner":
            if self.gunner_cooldown>0: self.gunner_cooldown-=dt
            else:
                dist = math.hypot(self.x-player_pos[0], self.y-player_pos[1])
                if dist<=GUNNER_RANGE:
                    enemy_bullets.append(Bullet(self.x,self.y,player_pos,GUNNER_BULLET_SPEED,GUNNER_DAMAGE,GUNNER_RANGE))
                    self.gunner_cooldown = GUNNER_SHOOT_COOLDOWN

        if self.kind=="bomber":
            if self.bomber_cooldown>0: self.bomber_cooldown-=dt
            else:
                dist = math.hypot(self.x-player_pos[0], self.y-player_pos[1])
                if dist<=BOMBER_THROW_RANGE:
                    bombs.append(Bomb((self.x,self.y), player_pos))
                    self.bomber_cooldown = 3.0

        if self.kind=="tank":
            if self.tank_attack_timer>0: self.tank_attack_timer-=dt

    def draw(self, surf):
        alpha=255
        if self.kind=="ghost" and not self.visible: alpha=70
        zs=pygame.Surface((self.radius*2+2,self.radius*2+2),pygame.SRCALPHA)
        pygame.draw.circle(zs, (*self.color, alpha), (self.radius+1,self.radius+1), self.radius)
        pygame.draw.circle(zs, (255,255,255), (self.radius+1-5, self.radius+1-5), 3)
        pygame.draw.circle(zs, (255,255,255), (self.radius+1+5, self.radius+1-5), 3)
        Zombie.draw_health_bar(zs, (self.radius+1, self.radius*2+2), self.hp, self.max_hp(), 36, 4)
        screen.blit(zs, (self.x - self.radius - 1, self.y - self.radius - 1))
        if self.kind=="mole" and self.mole_tunneling:
            ts=pygame.Surface((50,50),pygame.SRCALPHA)
            pygame.draw.circle(ts,(80,50,30,160),(25,25),20)
            screen.blit(ts,(self.x-25,self.y-25))

    def max_hp(self):
        if self.kind=="normal": return BASE_ZOMBIE_HP
        if self.kind=="tank": return TANK_HP
        if self.kind=="ghost": return GHOST_HP
        if self.kind=="gunner": return GUNNER_HP
        if self.kind=="bomber": return BOMBER_HP
        if self.kind=="mole": return MOLE_HP
        return BASE_ZOMBIE_HP

    @staticmethod
    def draw_health_bar(surf, pos, hp, max_hp, w, h):
        x,y=int(pos[0]-w/2), int(pos[1]-h-2)
        pygame.draw.rect(surf, HEALTH_BG, (x,y,w,h), border_radius=1)
        fill = int(w * (hp / max_hp))
        pygame.draw.rect(surf, HEALTH_FG, (x,y,fill,h), border_radius=1)

# -------------------- Mini-boss: Jugger Knight (Final phase) --------------------
class JuggerKnight:
    def __init__(self):
        self.x, self.y = WIDTH//2 + 150, HEIGHT//4
        self.size=40
        self.hp=1000  # requested: 1000 HP
        self.speed=1.0
        self.announce_timer=3.0
        self.alive=True
    def update(self,dt,player_pos):
        vx,vy=vec_towards((self.x,self.y),player_pos,self.speed)
        self.x+=vx; self.y+=vy
        if self.announce_timer>0: self.announce_timer-=dt
    def draw(self,surf):
        rect=pygame.Rect(self.x-self.size//2,self.y-self.size//2,self.size,self.size)
        pygame.draw.rect(surf,(0,0,0),rect)
        bw=200; bh=10
        pygame.draw.rect(surf,HEALTH_BG,(self.x-bw//2,self.y-self.size//2-14,bw,bh))
        fill=int(bw*(self.hp/1000))
        pygame.draw.rect(surf,HEALTH_FG,(self.x-bw//2,self.y-self.size//2-14,fill,bh))

# -------------------- Game --------------------
class Game:
    def __init__(self):
        self.state="menu"
        self.player=Player(load_money())
        self.bullets=[]; self.enemy_bullets=[]; self.bombs=[]; self.zombies=[]
        self.health_orbs=[]
        self.level=1; self.wave=1
        self.msg=t("level_wave", level=1, wave=1)
        self.buttons=[]
        self.info_page_index=0
        self.intermission_timer=0.0
        self.jugger=None
        self.win_message_timer=0.0
        self.story_unlocked=False
        self.story_page=0
        self.info_pages=[
            ("Normal Zombi / Normal Zombie","Yakın dövüş / Melee attacker.",(40,160,40)),
            ("Tank Zombi / Tank Zombie","Yavaş ama güçlü / Slow but strong.",(25,120,25)),
            ("Hayalet Zombi / Ghost Zombie","Görünmez olur / Turns invisible.",(60,200,60)),
            ("Silahlı Zombi / Gunner Zombie","Uzakta ateş eder / Shoots from distance.",(120,120,120)),
            ("Bombacı Zombi / Bomber Zombie","Bomba yollar / Throws bombs.",(200,60,60)),
            ("Köstebek Zombi / Mole Zombie","Yer altına girer / Burrows underground.",MOLE_BROWN),
        ]

    def reset_run(self):
        self.player=Player(self.player.money)
        self.bullets.clear(); self.enemy_bullets.clear(); self.bombs.clear(); self.zombies.clear(); self.health_orbs.clear()
        self.level=1; self.wave=1
        self.state="playing"
        self.msg=t("level_wave", level=self.level, wave=self.wave)
        self.jugger=None; self.win_message_timer=0.0
        self.spawn_wave()

    def draw_button(self,label,x,y,w,h,action,bg=None):
        rect=pygame.Rect(x,y,w,h)
        color=bg if bg else BTN_BG
        pygame.draw.rect(screen,color,rect,border_radius=6)
        pygame.draw.rect(screen,(100,100,100),rect,2,border_radius=6)
        txt=bigfont.render(label,True,BTN_FG)
        screen.blit(txt,(x+(w-txt.get_width())//2,y+(h-txt.get_height())//2))
        self.buttons.append((rect,label,action,color))

    def handle_button_click(self,pos):
        global current_lang
        for rect,label,action,color in self.buttons:
            if rect.collidepoint(pos):
                if action=="play": self.reset_run()
                elif action=="shop": self.state="shop"; self.msg=t("market_title")
                elif action=="info": self.state="zombie_info"; self.info_page_index=0
                elif action=="quit":
                    save_money(self.player.money); pygame.quit(); sys.exit()
                elif action=="buy_ak":
                    if self.player.money>=PRICE_AK47 and not self.player.has_ak47:
                        self.player.money-=PRICE_AK47; self.player.has_ak47=True; self.player.ak_reserve+=AK47_MAG_CAPACITY
                        if not self.player.has_shotgun: self.player.active_gun="ak47"
                elif action=="buy_ak_ammo":
                    if self.player.money>=PRICE_AK47_AMMO and self.player.has_ak47:
                        self.player.money-=PRICE_AK47_AMMO; self.player.ak_reserve+=AK47_MAG_CAPACITY
                elif action=="buy_shot":
                    if self.player.money>=PRICE_SHOTGUN and not self.player.has_shotgun:
                        self.player.money-=PRICE_SHOTGUN; self.player.has_shotgun=True; self.player.shot_reserve+=SHOTGUN_MAG_CAPACITY
                        if not self.player.has_ak47: self.player.active_gun="shotgun"
                elif action=="buy_shot_ammo":
                    if self.player.money>=PRICE_SHOTGUN_AMMO and self.player.has_shotgun:
                        self.player.money-=PRICE_SHOTGUN_AMMO; self.player.shot_reserve+=SHOTGUN_MAG_CAPACITY
                elif action=="buy_gloves":
                    if self.player.money>=PRICE_GLOVES and not self.player.has_gloves:
                        self.player.money-=PRICE_GLOVES; self.player.has_gloves=True
                elif action=="back_to_menu":
                    save_money(self.player.money); self.state="menu"
                elif action=="continue_next": self.enter_next_level()
                elif action=="info_next": self.info_page_index=(self.info_page_index+1)%len(self.info_pages)
                elif action=="info_prev": self.info_page_index=(self.info_page_index-1)%len(self.info_pages)
                elif action=="lang_tr":
                    current_lang = LANG_TR
                elif action=="lang_en":
                    current_lang = LANG_EN
                elif action=="story":
                    self.state="story"; self.story_page=0
                save_money(self.player.money)

    def total_zombies_for_level(self):
        return BASE_ZOMBIES_LEVEL1+(self.level-1)*ZOMBIES_PER_LEVEL_INCREMENT

    def zombies_distribution(self):
        total=self.total_zombies_for_level()
        kinds=["normal"]; weights=[6]
        if self.level>=2: kinds.append("ghost"); weights.append(4)
        if self.level>=3: kinds.append("tank"); weights.append(3)
        if self.level>=5: kinds.append("gunner"); weights.append(3)
        if self.level>=6: kinds.append("bomber"); weights.append(2)
        if self.level>=7: kinds.append("mole"); weights.append(2)
        return random.choices(kinds, weights=weights, k=total)

    def spawn_wave(self):
        self.zombies.clear()
        if self.level < TOTAL_LEVELS:
            dist=self.zombies_distribution()
            for kind in dist:
                x=random.choice([random.randint(-SPAWN_MARGIN,0), random.randint(WIDTH, WIDTH+SPAWN_MARGIN)])
                y=random.randint(0,HEIGHT)
                self.zombies.append(Zombie(kind,x,y))
            self.msg=t("level_wave", level=self.level, wave=self.wave)
        else:
            # Level 20: Jugger Knight fight only (BossZombie removed)
            if self.jugger is None:
                self.jugger = JuggerKnight()
                self.msg=t("jugger_appears")

    def next_wave_or_level(self):
        if self.level < TOTAL_LEVELS:
            if self.wave<WAVES_PER_LEVEL:
                self.wave+=1; self.state="intermission"; self.intermission_timer=INTERMISSION_TIME
                self.msg=t("intermission_msg", sec=int(self.intermission_timer))
            else:
                self.state="shop"; self.msg=f"{t('level_wave', level=self.level, wave=self.wave)} | {t('market_title')}"; self.wave=1
        else:
            # At level 20 there are no waves; jugger fight continues
            pass

    def enter_next_level(self):
        self.level+=1; self.player.level=self.level
        if self.level>TOTAL_LEVELS:
            self.state="gameover"; self.msg=t("win")
        else:
            self.state="playing"; self.spawn_wave()

    def update(self,dt):
        keys=pygame.key.get_pressed()

        if self.state=="intermission":
            self.intermission_timer-=dt
            if self.intermission_timer<=0:
                self.state="playing"; self.spawn_wave()
            else:
                self.msg=t("intermission_msg", sec=int(self.intermission_timer))

        elif self.state=="playing":
            self.player.update(dt,keys)

            if self.level == TOTAL_LEVELS and self.jugger is not None and self.jugger.alive:
                self.jugger.update(dt,(self.player.x,self.player.y))

            if self.player.mode=="gun" and self.player.can_shoot and not self.player.reloading:
                if pygame.mouse.get_pressed()[0]:
                    mx,my=pygame.mouse.get_pos()
                    if self.player.active_gun=="ak47" and self.player.has_ak47 and self.player.ak_mag>0:
                        self.bullets.append(Bullet(self.player.x,self.player.y,(mx,my),AK47_BULLET_SPEED,AK47_DAMAGE,AK47_RANGE))
                        self.player.ak_mag-=1; self.player.can_shoot=False; self.player.shoot_timer=self.player.shoot_cooldown
                    elif self.player.active_gun=="shotgun" and self.player.has_shotgun and self.player.shot_mag>0:
                        angles=[-SHOTGUN_SPREAD_DEG,-SHOTGUN_SPREAD_DEG//2,0,SHOTGUN_SPREAD_DEG//2,SHOTGUN_SPREAD_DEG]
                        for ang in angles[:SHOTGUN_PELLETS]:
                            self.bullets.append(ShotgunPellet(self.player.x,self.player.y,(mx,my),SHOTGUN_PELLET_SPEED,SHOTGUN_DAMAGE_PER_PELLET,SHOTGUN_RANGE,ang))
                        self.player.shot_mag-=1; self.player.can_shoot=False; self.player.shoot_timer=self.player.shoot_cooldown

            if self.player.mode=="punch" and pygame.mouse.get_pressed()[0] and self.player.punch_timer<=0:
                self.player.punch_timer=PUNCH_COOLDOWN
                radius,damage=self.player.punch_area()
                for z in list(self.zombies):
                    if isinstance(z, Zombie):
                        if z.kind=="ghost" and not z.visible: continue
                        if math.hypot(z.x-self.player.x, z.y-self.player.y)<=radius:
                            z.hp-=damage
                if self.jugger is not None and self.jugger.alive:
                    if math.hypot(self.jugger.x-self.player.x, self.jugger.y-self.player.y) <= radius + self.jugger.size/2:
                        self.jugger.hp = max(0, self.jugger.hp - damage)

            for z in list(self.zombies):
                if isinstance(z, Zombie):
                    z.update(dt,(self.player.x,self.player.y), self.bombs, self.enemy_bullets, self.zombies)
                    dist = math.hypot(z.x-self.player.x, z.y-self.player.y)
                    if dist <= z.radius + self.player.radius - 2:
                        if z.kind=="tank":
                            if z.tank_attack_timer<=0:
                                self.player.hp = max(0, self.player.hp - z.damage)
                                z.tank_attack_timer = TANK_COOLDOWN
                        else:
                            self.player.hp = max(0, self.player.hp - z.damage*dt*0.9)

            for b in list(self.bullets):
                b.update(dt)
                if not b.alive:
                    self.bullets.remove(b); continue
                hit_any=False
                if self.jugger is not None and self.jugger.alive:
                    if abs(self.jugger.x - b.x) <= self.jugger.size/2+6 and abs(self.jugger.y - b.y) <= self.jugger.size/2+6:
                        self.jugger.hp = max(0, self.jugger.hp - b.damage)
                        hit_any=True
                if hit_any and b in self.bullets:
                    self.bullets.remove(b); continue
                for z in list(self.zombies):
                    if isinstance(z, Zombie):
                        if z.kind=="ghost" and not z.visible: continue
                        if math.hypot(z.x-b.x, z.y-b.y) <= z.radius+5:
                            z.hp -= b.damage
                            hit_any=True
                            break
                if hit_any and b in self.bullets: self.bullets.remove(b)

            for bomb in list(self.bombs):
                bomb.update(dt)
                if not bomb.alive:
                    if math.hypot(bomb.x-self.player.x, bomb.y-self.player.y) <= BOMB_BLAST_RADIUS:
                        self.player.hp = max(0, self.player.hp - BOMB_BLAST_DAMAGE)
                    self.bombs.remove(bomb)

            alive=[]
            for z in self.zombies:
                if isinstance(z, Zombie):
                    if z.hp>0:
                        alive.append(z)
                    else:
                        if random.random()<HEALTH_ORB_CHANCE:
                            self.health_orbs.append(HealthOrb(z.x, z.y))
                        if random.random()<0.5:
                            self.player.money += 40; save_money(self.player.money)
            self.zombies = alive

            for orb in list(self.health_orbs):
                if math.hypot(orb.x-self.player.x, orb.y-self.player.y) < self.player.radius + orb.radius:
                    self.player.hp = min(self.player.max_hp, self.player.hp + HEALTH_ORB_HEAL)
                    self.health_orbs.remove(orb)

            if self.level < TOTAL_LEVELS:
                if not self.zombies and not self.bombs:
                    self.next_wave_or_level()
            else:
                # Level 20 end condition: Jugger defeated
                if self.jugger is not None and self.jugger.hp <= 0 and self.jugger.alive:
                    self.jugger.alive=False
                    self.state = "jugger_defeated"
                    self.story_unlocked = True
                    self.win_message_timer = 3.5

            if self.player.hp<=0:
                save_money(self.player.money)
                self.state="gameover"; self.msg=t("lose")

        elif self.state=="jugger_defeated":
            self.win_message_timer -= dt
            if self.win_message_timer <= 0:
                self.state = "menu"

    def draw(self):
        if self.state=="menu":
            draw_grid(screen)
            title=titlefont.render(t("title"),True,(255,60,60))
            screen.blit(title,(WIDTH//2-title.get_width()//2,120))
            money_txt=bigfont.render(t("menu_money", money=self.player.money),True,UI_TEXT)
            screen.blit(money_txt,(WIDTH//2-money_txt.get_width()//2,180))
            self.buttons.clear()
            if self.story_unlocked:
                self.draw_button(t("real_story"),WIDTH//2-120,200,240,50,"story")
            self.draw_button(t("play"),WIDTH//2-80,270,160,50,"play")
            # skip20 button removed
            self.draw_button(t("shop"),WIDTH//2-80,330,160,50,"shop")
            self.draw_button(t("info"),WIDTH//2-150,390,300,50,"info")
            self.draw_button(t("quit"),WIDTH//2-80,450,160,50,"quit")
            self.draw_button(LANG_TR["lang_tr"], 40, HEIGHT-70, 160, 46, "lang_tr")
            self.draw_button(LANG_EN["lang_en"], WIDTH-200, HEIGHT-70, 160, 46, "lang_en")
            return

        if self.state=="zombie_info":
            draw_grid(screen)
            self.buttons.clear()
            title=titlefont.render(t("info_title"),True,(255,60,60))
            screen.blit(title,(WIDTH//2-title.get_width()//2,40))
            name,desc,color = self.info_pages[self.info_page_index]
            left_rect=pygame.Rect(100,140,360,280); right_rect=pygame.Rect(540,140,360,280)
            pygame.draw.rect(screen,(230,230,230),left_rect,border_radius=8)
            pygame.draw.rect(screen,BLACK,left_rect,2,border_radius=8)
            pygame.draw.rect(screen,(230,230,230),right_rect,border_radius=8)
            pygame.draw.rect(screen,BLACK,right_rect,2,border_radius=8)
            name_txt=bigfont.render(name,True,BLACK); screen.blit(name_txt,(left_rect.x+20,left_rect.y+20))
            desc_txt=font.render(desc,True,BLACK); screen.blit(desc_txt,(left_rect.x+20,left_rect.y+70))
            preview=pygame.Surface((right_rect.width,right_rect.height),pygame.SRCALPHA)
            cx,cy=right_rect.width//2,right_rect.height//2
            pygame.draw.circle(preview,color,(cx,cy),28)
            pygame.draw.circle(preview,(255,255,255),(cx-8,cy-8),4)
            pygame.draw.circle(preview,(255,255,255),(cx+8,cy-8),4)
            screen.blit(preview,(right_rect.x,right_rect.y))
            self.draw_button(t("info_prev"),left_rect.x,left_rect.bottom+20,160,40,"info_prev")
            self.draw_button(t("info_next"),right_rect.right-160,right_rect.bottom+20,160,40,"info_next")
            self.draw_button(t("back_to_menu"),WIDTH-220,HEIGHT-70,200,46,"back_to_menu")
            return

        if self.state=="shop":
            draw_grid(screen, override_bg=DARK_GRAY_BG, grid_alpha=30)
            header=titlefont.render(t("market_title"),True,(50,50,50)); screen.blit(header,(WIDTH//2-header.get_width()//2,30))
            money_txt=bigfont.render(t("market_money", money=self.player.money),True,(30,30,30)); screen.blit(money_txt,(WIDTH//2-money_txt.get_width()//2,75))
            info_txt=font_sm.render(t("market_tip"),True,(30,30,30))
            screen.blit(info_txt,(WIDTH//2-info_txt.get_width()//2,100))
            self.buttons.clear()
            self.draw_button(t("buy_ak", price=PRICE_AK47),140,140,220,40,"buy_ak")
            self.draw_button(t("buy_shotgun", price=PRICE_SHOTGUN),140,195,260,40,"buy_shot")
            self.draw_button(t("buy_ak_ammo", price=PRICE_AK47_AMMO),560,140,320,40,"buy_ak_ammo")
            self.draw_button(t("buy_shot_ammo", price=PRICE_SHOTGUN_AMMO),560,195,320,40,"buy_shot_ammo")
            self.draw_button(t("buy_gloves", price=PRICE_GLOVES),140,250,280,40,"buy_gloves")
            self.draw_button(t("continue_next"),140,310,320,46,"continue_next")
            self.draw_button(t("back_to_menu"), WIDTH-220, HEIGHT-70, 200, 46, "back_to_menu")
            return

        if self.state=="intermission":
            draw_grid(screen)
            msg_txt=titlefont.render(self.msg,True,(50,50,50))
            screen.blit(msg_txt,(WIDTH//2-msg_txt.get_width()//2,HEIGHT//2-40))
            tip=font.render(t("intermission_tip"),True,UI_TEXT)
            screen.blit(tip,(WIDTH//2-tip.get_width()//2,HEIGHT//2+10))
            return

        if self.state=="playing":
            draw_grid(screen)
            hud=font.render(self.msg,True,UI_TEXT); screen.blit(hud,(15,15))
            mode_txt=font.render(t("mode", mode=(t("mode_punch") if self.player.mode=="punch" else t("mode_gun"))),True,UI_TEXT)
            screen.blit(mode_txt,(15,40))
            ammo_txt=font.render(t("ammo", akm=self.player.ak_mag, akr=self.player.ak_reserve, sm=self.player.shot_mag, sr=self.player.shot_reserve),True,UI_TEXT)
            screen.blit(ammo_txt,(15,60))
            money_txt=font.render(t("money_hud", money=self.player.money),True,UI_TEXT); screen.blit(money_txt,(15,80))
            lvl_txt=font.render(t("level_hud", level=self.level, wave=self.wave, maxwave=WAVES_PER_LEVEL),True,UI_TEXT); screen.blit(lvl_txt,(15,100))
            if self.player.reload_message_timer>0:
                rm=smallfont.render(t("reloading"),True,RELOAD_MSG_COLOR)
                screen.blit(rm,(WIDTH-rm.get_width()-15,15))

            self.player.draw(screen)
            for orb in self.health_orbs: orb.draw(screen)
            for b in self.bullets: b.draw(screen)
            for bomb in self.bombs: bomb.draw(screen)
            for z in self.zombies: z.draw(screen)
            if self.level == TOTAL_LEVELS and self.jugger is not None and self.jugger.alive:
                self.jugger.draw(screen)
                if self.jugger.announce_timer>0:
                    ann=titlefont.render(t("jugger_here"),True,(255,255,255))
                    screen.blit(ann,(WIDTH//2-ann.get_width()//2, 60))

        if self.state=="jugger_defeated":
            draw_grid(screen)
            txt=titlefont.render(t("win"),True,(255,255,255))
            screen.blit(txt,(WIDTH//2-txt.get_width()//2, 220))
            txt2=bigfont.render(t("story_unlocked"),True,(255,255,0))
            screen.blit(txt2,(WIDTH//2-txt2.get_width()//2, 280))

        if self.state=="gameover":
            draw_grid(screen)
            over=titlefont.render(self.msg,True,(200,50,50))
            screen.blit(over,(WIDTH//2-over.get_width()//2,HEIGHT//2-80))
            tip=font.render(t("esc_tip"),True,UI_TEXT)
            screen.blit(tip,(WIDTH//2-tip.get_width()//2,HEIGHT//2-40))

        if self.state=="story":
            draw_grid(screen, override_bg=(235,235,235), grid_alpha=20)
            self.buttons.clear()
            left_rect=pygame.Rect(60,120,420,420)
            right_rect=pygame.Rect(520,120,420,420)
            pygame.draw.rect(screen,(245,245,245),left_rect,border_radius=10)
            pygame.draw.rect(screen,(200,200,200),left_rect,2,border_radius=10)
            pygame.draw.rect(screen,(245,245,245),right_rect,border_radius=10)
            pygame.draw.rect(screen,(200,200,200),right_rect,2,border_radius=10)

            name_txt=titlefont.render(t("endo_name"),True,(30,30,30))
            screen.blit(name_txt,(left_rect.x+20,left_rect.y-60))

            preview=pygame.Surface((180,180),pygame.SRCALPHA)
            cx,cy=90,90
            pygame.draw.circle(preview,(0,0,0),(cx-25,cy),70)
            pygame.draw.circle(preview,(60,120,200),(cx+25,cy),70)
            pygame.draw.circle(preview,(255,255,255),(cx-15,cy-20),8)
            pygame.draw.circle(preview,(15,15,15),(cx+20,cy-20),8)
            screen.blit(preview,(left_rect.x+20,left_rect.y+20))

            feat_title=bigfont.render(t("endo_features_title"),True,(30,30,30))
            screen.blit(feat_title,(left_rect.x+220,left_rect.y+20))
            features=[]
            if self.player.has_gloves: features.append("Demir Eldiven / Iron Gloves")
            if self.player.has_ak47: features.append("AK-47")
            if self.player.has_shotgun: features.append("Pompalı / Shotgun")
            features.append(f"Seviye / Level: {self.level}")
            y=left_rect.y+60
            for ftxt in features:
                line=font.render(ftxt,True,(40,40,40))
                screen.blit(line,(left_rect.x+220,y)); y+=28

            story_pages = [
                "Jugger Knight mezarlıktan yükselir; eski dostluklar ve kırık ittifaklar sahneyi belirler. "
                "Onu alt ettiğinde gerçek hikaye açılır: Endo, dostlarının ruhlarını taşıyarak yeni bir yola çıkar.",
                "Endo güç ve vicdan arasında kalır. İnsanlarla kurduğu bağlar onu Zombi Krallığının ötesine taşır.",
                "Gerçek hikaye burada başlıyor — seçimlerin bedeli ve dostluğun gücü."
            ]
            story_title=bigfont.render(t("endo_story_title"),True,(30,30,30))
            screen.blit(story_title,(right_rect.x+20,right_rect.y+20))
            text_area = pygame.Surface((right_rect.width-40, right_rect.height-100), pygame.SRCALPHA)
            def draw_wrapped(surface, text, x, y, color=(20,20,20), max_width=right_rect.width-40):
                words=text.split(' ')
                line=""; yy=y
                for w in words:
                    test=line + w + " "
                    if font.size(test)[0] <= max_width:
                        line=test
                    else:
                        surface.blit(font.render(line,True,color),(x,yy)); yy += 24; line=w + " "
                if line:
                    surface.blit(font.render(line,True,color),(x,yy))
            draw_wrapped(text_area, story_pages[self.story_page], 0, 0)
            screen.blit(text_area,(right_rect.x+20,right_rect.y+60))
            if self.story_page > 0:
                self.draw_button(t("story_prev"), right_rect.x+20, right_rect.bottom-60, 180, 40, "story_prev")
            if self.story_page < len(story_pages)-1:
                self.draw_button(t("story_next"), right_rect.right-200, right_rect.bottom-60, 180, 40, "story_next")
            self.draw_button(t("back_to_menu"), WIDTH-220, HEIGHT-70, 200, 46, "back_to_menu")

    def handle_events(self, events):
        for event in events:
            if event.type==pygame.QUIT:
                save_money(self.player.money); pygame.quit(); sys.exit()
            elif event.type==pygame.KEYDOWN:
                if event.key==pygame.K_ESCAPE:
                    if self.state in ("playing","shop","intermission","zombie_info","jugger_defeated","story","gameover"):
                        self.state="menu"
                if self.state=="playing":
                    if event.key==pygame.K_1: self.player.switch_to_punch()
                    elif event.key==pygame.K_2: self.player.switch_to_gun()
                    elif event.key==pygame.K_TAB: self.player.toggle_gun()
                    elif event.key==pygame.K_r: self.player.start_reload()
                elif self.state=="intermission":
                    if event.key==pygame.K_r: self.player.start_reload()
            elif event.type==pygame.MOUSEBUTTONDOWN:
                if event.button==1:
                    pos=event.pos
                    if self.state in ("menu","shop","zombie_info","story"):
                        clicked_story_nav=False
                        for rect,label,action,color in list(self.buttons):
                            if rect.collidepoint(pos):
                                if action=="story_prev":
                                    self.story_page=max(0,self.story_page-1); clicked_story_nav=True
                                elif action=="story_next":
                                    self.story_page=min(self.story_page+1, 2); clicked_story_nav=True
                        if not clicked_story_nav:
                            self.handle_button_click(pos)

    def run(self):
        running=True
        while running:
            dt=clock.tick(FPS)/1000.0
            events=pygame.event.get()
            self.handle_events(events)
            self.update(dt)
            self.draw()
            pygame.display.flip()

# -------------------- Main --------------------
def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
