#Create your own shooter
from pygame import *
from random import randint



            
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (50,50))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
        def update(self):
            keys = key.get_pressed()
            if keys[K_LEFT] and self.rect.x >5:
                self.rect.x -= self.speed
            if keys[K_RIGHT] and self.rect.x < 700 - 80:
                self.rect.x += self.speed
class Player(GameSprite):
        def update(self):
            keys = key.get_pressed()
            if keys[K_LEFT] and self.rect.x >5:
                self.rect.x -= self.speed
            if keys[K_RIGHT] and self.rect.x < 700 - 80:
                self.rect.x += self.speed
            if keys[K_UP] and self.rect.y >5:
                self.rect.y -= self.speed
            if keys[K_DOWN] and self.rect.y < 500 - 80:
                self.rect.y += self.speed
            

        def fire(self):
            bullet = Bullet('w_bullet.png',self.rect.x,self.rect.y,100)
            bullets.add(bullet)
        def fire2(self):
            bullet2 = Bullet("hinkag.png",self.rect.x,self.rect.y,100)
            bullets2.add(bullet2)


class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global missed
        if self.rect.y >= 500 :
            self.rect.x = randint(5,700-5)
            self.rect.y = 0
            missed +=1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill()   


    



missed = 0

font.init()
font1 = font.Font(None,36)
font2 = font.Font(None,76)

p1= Player("tanjiro2.png",700/2,500-50,15)

bullets = sprite.Group()
bullets2 = sprite.Group()
enemys = sprite.Group()

for i in range(1, 6):
    e1 = Enemy("ufo.png", randint(80, 700-80),0,1)
    enemys.add(e1)

enemys2 = sprite.Group()

for i in range(1, 6):
    e2 = Enemy("asteroid.png", randint(80, 700-80),0,1)
    enemys2.add(e2)

window = display.set_mode((700,500))
display.set_caption("Shooter")

bg = image.load("galaxy.jpg")
backgorund = transform.scale(bg,(700,500))

mixer.init()
mixer.music.load("desl.mp3")
mixer.music.play()

fire_sound = mixer.Sound("pokeeffects.mp3")
hono_sound = mixer.Sound("hono.mp3")

lost_sound = mixer.Sound("poklssound.mp3")

game = True
fps = time.Clock()
score = 0
play = True

while game is True:
    if play == True:
        window.blit(backgorund,(0,0))
        enemys.draw(window)
        enemys.update()
        enemys2.draw(window)
        enemys2.update()
        p1.reset()
        p1.update()
        bullets.update()
        bullets.draw(window)
        bullets2.update()
        bullets2.draw(window)

       

        
        missed_font = font1.render("Missed:"+str(missed),1,(255,255,255))
        window.blit(missed_font,(20,40))

        score_font = font1.render("Score:"+str(score),1,(255,255,255))
        window.blit(score_font,(20,10))
  
        
        if sprite.groupcollide(enemys,bullets,True,True):
            score += 1
            e1 = Enemy("ufo.png", randint(80, 700-80),0,1)
            enemys.add(e1)
        if sprite.groupcollide(enemys2,bullets,True,True):
            score += 1
            e2 = Enemy("asteroid.png", randint(80, 700-80),0,1)
            enemys2.add(e2)
        if sprite.spritecollide(p1,enemys,False):
            play = False
            lose_font = font2.render("You Lose",1, (255,0,0))
            window.blit(lose_font, (250,250))
        if sprite.spritecollide(p1,enemys2,False):
            play = False
            lose_font = font2.render("You Lose",1, (255,0,0))
            window.blit(lose_font, (250,250))
        if score  > 100:
            play = False
            win_font = font2.render("You Win",1, (255,0,0))
            window.blit(win_font, (250,250))

        if missed  > 30:
            play = False
            lose_font = font2.render("You lose",1, (255,0,0))
            window.blit(lose_font, (250,250))
            
        if play == False:    
            lost_sound.play()
            mixer.music.stop()
  
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE :
                p1.fire()
                fire_sound.play()
            if e.key == K_b :
                p1.fire2()
                hono_sound.play()
                      



    fps.tick(60)
    display.update()


    
        


    
    