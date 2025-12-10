import pgzrun
from pygame import Rect

WIDTH, HEIGHT, TITLE = 800, 600, "Alien Escape"
current_state = "menu"
sound_on = True

class Hero(Actor):
    def __init__(self):
        super().__init__('hero_green_idle')
        self.pos = (50, 400)
        self.vel_y, self.speed = 0, 5
        self.is_jumping, self.facing_right = False, True
        
        self.anim_timer = 0
        self.walk_idx = 0
        self.walk_imgs = ['hero_green_walk_a', 'hero_green_walk_b']

    def update(self):
        moving = False
        if keyboard.left:
            self.x -= self.speed
            self.facing_right = False
            moving = True
        elif keyboard.right:
            self.x += self.speed
            self.facing_right = True
            moving = True
        
        if keyboard.space and not self.is_jumping:
            self.vel_y = -18
            self.is_jumping = True
            if sound_on:
                try: sounds.sfx_jump.play()
                except: pass
        
        self.vel_y += 1
        self.y += self.vel_y

        for wall in platforms:
            if self.colliderect(wall):
                if self.vel_y > 0 and self.bottom < wall.bottom + 10:
                    self.bottom = wall.top
                    self.vel_y, self.is_jumping = 0, False
        
        if self.is_jumping:
            self.image = 'hero_green_jump'
        elif moving:
            self.anim_timer += 1
            if self.anim_timer > 5:
                self.anim_timer = 0
                self.walk_idx = (self.walk_idx + 1) % 2
                self.image = self.walk_imgs[self.walk_idx]
        else:
            self.image = 'hero_green_idle'
        self.flip_x = not self.facing_right

class Enemy(Actor):
    def __init__(self, x, y, enemy_type):
        self.type = enemy_type
        if self.type == 'slime':
            img = 'slime_normal_rest'
            self.frames = ['slime_normal_walk_a', 'slime_normal_walk_b']
            self.speed, self.range = 3, 150
        else:
            img = 'barnacle_attack_rest'
            self.frames = ['barnacle_attack_a', 'barnacle_attack_b']
            self.speed, self.range = 1, 60
            
        super().__init__(img)
        self.pos = (x, y)
        self.start_x, self.direction = x, 1
        self.timer, self.idx = 0, 0

    def update(self):
        self.x += self.speed * self.direction
        if abs(self.x - self.start_x) > self.range:
            self.direction *= -1
        
        self.timer += 1
        if self.timer > 10:
            self.timer, self.idx = 0, (self.idx + 1) % 2
            self.image = self.frames[self.idx]

player = Hero()
enemies = [Enemy(450, 525, 'slime'), Enemy(650, 295, 'barnacle')]

try: flag = Actor('sign_exit', (750, 180))
except: flag = Actor('hero_green_idle', (750, 150)) 

platforms = [
    Rect(0, 550, 800, 50), Rect(300, 430, 200, 20),
    Rect(550, 320, 200, 20), Rect(700, 200, 100, 20)
]

btns = {
    'start': Rect(300, 200, 200, 60),
    'sound': Rect(300, 300, 200, 60),
    'quit': Rect(300, 400, 200, 60)
}

music_file = 'sfx_magic' 
try:
    if not music.is_playing(music_file):
        music.play(music_file) 
        music.set_volume(0.4)
except: pass

def update():
    global current_state
    if current_state == "game":
        player.update()
        for e in enemies:
            e.update()
            p_rect = Rect(player.left, player.top, player.width, player.height)
            e_rect = Rect(e.left, e.top, e.width, e.height)
            
            if p_rect.inflate(-10,-10).colliderect(e_rect.inflate(-10,-10)):
                if sound_on:
                    try: sounds.sfx_hurt.play()
                    except: pass
                current_state = "game_over"
        
        if player.colliderect(flag):
            if sound_on:
                try: sounds.sfx_gem.play()
                except: pass
            current_state = "win"

def draw():
    screen.clear()
    if current_state == "menu":
        screen.fill((30, 30, 30))
        screen.draw.text("ALIEN ESCAPE", center=(400, 100), fontsize=60, color="green")
        
        screen.draw.filled_rect(btns['start'], (0, 100, 0))
        screen.draw.text("START", center=btns['start'].center, fontsize=30)
        
        color = (0, 0, 150) if sound_on else (150, 0, 0)
        txt = "SOUND: ON" if sound_on else "SOUND: OFF"
        screen.draw.filled_rect(btns['sound'], color)
        screen.draw.text(txt, center=btns['sound'].center, fontsize=30)
        
        screen.draw.filled_rect(btns['quit'], (100, 0, 0))
        screen.draw.text("QUIT", center=btns['quit'].center, fontsize=30)
    
    elif current_state == "game":
        screen.fill((20, 20, 40))
        for w in platforms: screen.draw.filled_rect(w, (180, 60, 60))
        flag.draw()
        player.draw()
        for e in enemies: e.draw()
    
    else: 
        color = "green" if current_state == "win" else "red"
        msg = "YOU WIN!" if current_state == "win" else "GAME OVER"
        screen.fill((10, 10, 10))
        screen.draw.text(msg, center=(400, 300), fontsize=80, color=color)
        screen.draw.text("Press R to Restart", center=(400, 400), fontsize=40)

def on_mouse_down(pos):
    global current_state, sound_on
    if current_state == "menu":
        if btns['start'].collidepoint(pos): reset_game()
        elif btns['sound'].collidepoint(pos):
            sound_on = not sound_on
            if sound_on:
                try: music.play(music_file)
                except: pass
            else: music.stop()
        elif btns['quit'].collidepoint(pos): quit()

def on_key_down(key):
    global current_state
    if current_state in ["game_over", "win"] and key == keys.R:
        current_state = "menu"

def reset_game():
    global player, current_state
    player.pos, player.vel_y = (50, 400), 0
    current_state = "game"

pgzrun.go()

