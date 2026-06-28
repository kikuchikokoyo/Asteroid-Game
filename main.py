import pygame,sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state,log_event
from player import Player
from asteroid import *
from asteroidfield import *
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")    
    pygame.init()
    #新增四種Group方便game loop
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    shots=pygame.sprite.Group()
    #把四種class分類到各種Group裡面
    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers=(updatable,drawable,shots)
    #生成Field Screen Player Clock
    asteroidfield = AsteroidField()
    screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock=pygame.time.Clock()
    dt=0.0
    player=Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    
    while True:
        #不知道
        log_state()
        #如果按下X就會結束遊戲
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #確認背景色
        screen.fill("black")
        #我不知道
        updatable.update(dt)
        for ast in asteroids:
            if ast.collides_with(player):
                log_event("player_hit")
                print ("Game over!")
                sys.exit()
            for bullet in shots:
                if bullet.collides_with(ast):
                    log_event("asteroid_shot")
                    bullet.kill()
                    ast.split()

        #畫每一個物件出來
        for obj in drawable:
            obj.draw(screen)
        #更新畫面
        pygame.display.flip()
        #不知道
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
