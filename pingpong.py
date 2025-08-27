
import pygame


pygame.init()

game_state = {
    "platforms": {
        "0": 600 // 2 - 50,
        "1": 600 // 2 - 50,
    },
    "ball":{
        "x": 800 // 2,
        "y": 600 // 2,
    }
}


window = pygame.display.set_mode([800 ,600])
fps = pygame.time.Clock()

PLATFORM_H = 100
PLATFORM_SPEED = 5

font_main = pygame.font.Font(None, 32)


while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            exit()

        plant1 = pygame.Rect(20, game_state["platforms"]["0"],20,PLATFORM_H)
        plant2 = pygame.Rect(760, game_state["platforms"]["1"],20,PLATFORM_H)

        window.fill([123,123,123])
        pygame.draw.rect(window, [255, 0 ,0 ],plant1)
        pygame.draw.rect(window, [0, 0, 255],plant2)

        pygame.draw.circle(window, [255,0,0], [game_state["ball"]["x"], game_state["ball"]["y"]], 10)
        score_text = font_main.render(f"{game_state['scores'][0]} : {game_state['scores'][1]}", True, (255,255,255))
        window.blit(score_text, (800// 2 - 25 , 20 ))



        pygame.display.flip()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            game_state["platforms"]["0"] -= PLATFORM_SPEED

        keys = pygame.key.get_pressed()
        if keys[pygame.K_s]:
            game_state["platforms"]["0"] += PLATFORM_SPEED


        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            game_state["platforms"]["1"] -= PLATFORM_SPEED

        keys = pygame.key.get_pressed()
        if keys[pygame.K_s]:
            game_state["platforms"]["1"] += PLATFORM_SPEED
        fps.tick(60)