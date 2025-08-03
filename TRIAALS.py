import pygame
import time
from pygame import mixer
from tkinter import *
import random

pygame.init()
clock = pygame.time.Clock()

white = (255, 255, 255)
black = (0, 0, 0)
grey = (100, 100, 100)
red = (255, 0, 0)
blank=(20,50, 30)
# display_surface

gd = pygame.display.set_mode((1520, 800))
home=pygame.image.load("HOme page.png")
home=pygame.transform.scale(home,(1520,800))
ad=pygame.display.set_mode((1520,800))






def Message(size, mess, x_pos, y_pos):
    font = pygame.font.SysFont(None, size)
    render = font.render(mess, True, white)
    gd.blit(render, (x_pos, y_pos))


def Car():

        car_img=pygame.image.load("car.jpg.png")
        car_img=pygame.transform.scale(car_img,(150,150))
        e_car=pygame.image.load("ec.png")
        e_car=pygame.transform.scale(e_car,(150,150))
        obstacle=pygame.image.load("picture1.png")
        obstacle=pygame.transform.scale(obstacle,(80,80))
        bachi=pygame.image.load("obstecales.jpeg.png")
        bachi=pygame.transform.scale(bachi,(250,250))
        background=pygame.image.load("road.png")
        background=pygame.transform.scale(background,(1510,800))
        rule=pygame.image.load("Untitled.png")
        enemyImg = []
        enemyX = []
        enemyY = []
        enemyX_change = []
        enemyY_change = []
        num_of_enemies = 24
        obstacleImg = []
        obstacleX = []
        obstacleY = []
        obstacleX_change = []
        obstacleY_change = []
        num_of_obstacle = 24
        bachiImg = []
        bachiX = []
        bachiY = []
        bachiX_change = []
        bachiY_change = []
        num_of_bachi = 24


        for i in range(num_of_enemies):
            enemyImg.append(pygame.image.load('ec.png'))
            enemyX.append(random.randint(0, 736))
            enemyY.append(random.randint(50, 150))
            enemyX_change.append(40)
            enemyY_change.append(400)

        for i in range(num_of_obstacle):
            obstacleImg.append(pygame.image.load('obstecales.jpeg.png'))
            obstacleX.append(random.randint(0, 736))
            obstacleY.append(random.randint(50, 150))
            obstacleX_change.append(40)
            obstacleY_change.append(400)

        for i in range(num_of_bachi):
            bachiImg.append(pygame.image.load('bachi.jpeg'))
            bachiX.append(random.randint(50, 150))
            bachiY.append(random.randint(0, 736))
            bachiX_change.append(40)
            bachiY_change.append(4)

        def Message(size, mess, x_pos, y_pos):
            font = pygame.font.SysFont(None, size)
            render = font.render(mess, True, white)
            gd.blit(render, (x_pos, y_pos))

        def enemy(x, y, i):
            screen.blit(enemyImg[i], (x, y))

        def OBSTACLE(x, y, i):
            screen.blit(obstacleImg[i], (x, y))

        def CHILD(x, y, i):
            screen.blit(bachi[i], (x, y))

        def car(x, y):
            gd.blit(car_img, (x, y))
            if x <= 200 or x >= 1150:
                font = pygame.font.SysFont(None, 100)
                screen_text = font.render("GAME-OVER", True, black)
                gd.blit(screen_text, (600, 350))
                pygame.display.update()
                mixer.music.load('explosion.wav')
                mixer.music.play()
                clock.tick(0.17)
                game_intro()

        def enmy_car(x_r, y_r):
            gd.blit(e_car, (x_r, y_r))
            # gd.blit()

        def obs_car(a_r, z_r):
            gd.blit(obstacle, (a_r, z_r))
            # gd.blit()

        def child(l_r, m_r):
            gd.blit(bachi, (l_r, m_r))
            # gd.blit()

        def button(x_button, y_button, mess_b):
            pygame.draw.rect(gd, black, [x_button, y_button, 115, 50])
            Message(50, mess_b, x_button, y_button)
            mouse = pygame.mouse.get_pos()
            click = pygame.mouse.get_pressed()
            if x_button < mouse[0] < x_button + 100 and y_button < mouse[1] < y_button + 30:
                pygame.draw.rect(gd, grey, [x_button, y_button, 115, 50])
                Message(50, mess_b, x_button, y_button)
                if click == (1, 0, 0) and mess_b == "PLAY":
                    Game_loop()
                elif click == (1, 0, 0) and mess_b == "QUIT":
                    Welcome()
                elif click == (1, 0, 0) and mess_b == "RULES":
                    rule_game()

        def car_crash(x, x_r, y, y_r):
            if x_r < x < x_r + 60 and y_r < y < y_r + 60 or x_r < x + 60 < x_r + 90 and y_r < y < y_r + 90:
                Message(50, "CRASHED!", 700, 300)
                pygame.display.update()
                mixer.music.load('explosion.wav')
                mixer.music.play()
                time.sleep(1)

                game_intro()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        Welcome()
                    mixer.music.load('explosion.wav')
                    mixer.music.play()

        def ob_crash(x, a_r, y, b_r):
            if a_r < x < a_r + 60 and b_r < y < b_r + 60 or a_r < x + 60 < a_r + 90 and b_r < y < b_r + 90:
                Message(50, "CRASHED!", 700, 300)
                pygame.display.update()
                mixer.music.load('explosion.wav')
                mixer.music.play()
                time.sleep(1)
                game_intro()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        Welcome()
                    mixer.music.load('explosion.wav')
                    mixer.music.play()

        def ch_crash(x, l_r, y, m_r):
            if l_r < x < l_r + 60 and m_r < y < m_r + 60 or l_r < x + 60 < l_r + 90 and m_r < y < m_r + 90:
                Message(50, "CRASHED!", 700, 300)
                pygame.display.update()
                mixer.music.load('explosion.wav')
                mixer.music.play()
                time.sleep(1)
                game_intro()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        Welcome()
                    mixer.music.load('explosion.wav')
                    mixer.music.play()

        def score(count):
            font = pygame.font.SysFont(None, 50)
            screen_text = font.render('score :' + str(count), True, black)
            gd.blit(screen_text, (0, 0))

        def Highestscore():
            with open("highest score.txt", "r") as f:
                return f.read()

        def rule_game():
            gd.blit(rule, (0, 0))
            game_over = False
            while game_over == False:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        game_intro()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_KP_ENTER:
                            game_intro()
                pygame.display.update()

        def game_intro():
            intro = False
            while intro == False:
                gd.blit(background, (0, 0))
                button(500, 300, "PLAY")
                button(1000, 300, "QUIT")
                button(750, 200, "RULES")
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        Welcome()

                pygame.display.update()
                try:
                    heighestscore = int(getHeighestscore())
                except:
                    heighestscore = 0

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0:
            enemyX_change[i] = 4
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 736:
            enemyX_change[i] = -4
            enemyY[i] += enemyY_change[i]

        obstacleX[i] += obstacleX_change[i]
        if obstacleX[i] <= 0:
            obstacleX_change[i] = 4
            obstacleY[i] += obstacleY_change[i]
        elif obstacleX[i] >= 736:
            obstacleX_change[i] = -4
            obstacleY[i] += obstacleY_change[i]

        bachiX[i] += bachiX_change[i]
        if bachiX[i] <= 0:
            bachiX_change[i] = 4
            bachiY[i] += bachiX_change[i]
        elif bachiX[i] >= 736:
            bachiX_change[i] = -4
            bachiY[i] += bachiY_change[i]

        def Game_loop():
            mixer.music.load('background.wav')
            mixer.music.play(-1)
            x = 300
            count = 0
            x_r = random.randrange(200, 1200)
            y_r = 200
            a_r = random.randrange(200, 1200)
            b_r = 200
            y = 490
            l_r = random.randrange(200, 1200)
            m_r = 0
            x_change = 0
            y_change = 0

            game_over = False
            while game_over == False:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        Welcome()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_LEFT:
                            x_change = +25
                        elif event.key == pygame.K_RIGHT:
                            x_change = -25
                        elif event.key == pygame.K_UP:
                            y_change = +25
                        elif event.key == pygame.K_DOWN:
                            y_change = -25
                        elif event.key == pygame.K_SPACE:
                            y_change = +25
                        elif event.key == pygame.KMOD_SHIFT:
                            x_change += 25
                    if event.type == pygame.KEYUP:
                        if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                            x_change = 0
                        elif event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                            y_change = 0
                gd.blit(background, (0, 0))

                car(x, y)
                score(count)
                highestscore = int(Highestscore())
                if (highestscore < count):
                    highestscore = count
                with open("highest score.txt", "w") as f:
                    f.write(str(highestscore))
                if game_over == True:
                    if highestscore > count:
                        gd.blit(background, (0, 0))
                        time.sleep(1)

                # Message(50, f"Highest score{highestscore}", 0, 30)
                font = pygame.font.SysFont(None, 50)
                screen_text = font.render(f"Highest score{highestscore}", True, black)
                gd.blit(screen_text, (0, 30))
                enmy_car(x_r, y_r)
                enmy_car(x_r, y_r)
                obs_car(a_r, b_r)
                obs_car(a_r, b_r)
                child(l_r, m_r)
                m_r += 30
                y_r += 20
                b_r += 20
                if y_r == 600:
                    y_r = 0
                    x_r = random.randrange(200, 1200)
                    count += 1
                car_crash(x, x_r, y, y_r)

                if b_r == 600:
                    b_r = 0
                    a_r = random.randrange(200, 1200)
                    count += 1
                ob_crash(x, a_r, y, b_r)

                if m_r == 600:
                    m_r = 0
                    l_r = random.randrange(200, 1200)
                    count += 1
                ch_crash(x, l_r, y, m_r)

                x = x - x_change
                y = y - y_change
                if count <= 20:
                    Message(80, "LEVEL-1", 700, 10)
                    clock.tick(50)
                elif count <= 40:
                    Message(80, "LEVEL-2", 700, 10)
                    clock.tick(70)
                elif count <= 60:
                    Message(80, "LEVEL-3", 700, 10)
                    clock.tick(90)
                elif count <= 80:
                    Message(80, "LEVEL-4", 700, 10)
                    clock.tick(110)
                elif count <= 100:

                    Message(80, "LEVEL-5", 700, 10)
                    clock.tick(130)
                elif count <= 72:
                    Message(50, "LEVEL - 6", 350, 10)
                    clock.tick(90)
                elif count <= 84:
                    Message(50, "LEVEL-7", 350, 10)
                    clock.tick(100)
                elif count <= 96:
                    Message(50, "LEVEL-8", 350, 10)
                    clock.tick(110)
                elif count <= 108:
                    Message(50, "LEVEL-9", 350, 10)
                    clock.tick(120)
                elif count <= 120:
                    Message(50, "LEVEL-10", 350, 10)
                    clock.tick(130)


                pygame.display.update()

        game_intro()

        pygame.display.update()
        pygame.quit()
        quit()


def Basket():

   # global varibale
    width = 1520
    heigth = 800
    screen = pygame.display.set_mode((width, heigth))
    fps = 60
    clock = pygame.time.Clock()

    # images
    background = pygame.image.load("background.png").convert_alpha()
    background = pygame.transform.scale(background,(1520,800))
    base = pygame.image.load("road.jpg").convert_alpha()
    base =pygame.transform.scale(base,(1520,75))
    basketball = pygame.image.load("basketball.png").convert_alpha()
    basketball= pygame.transform.scale(basketball,(70,70))
    pole = pygame.image.load("pole.png").convert_alpha()
    basket = pygame.image.load("basket.png").convert_alpha()
    basket = pygame.transform.scale(basket,(125,125))
    rule = pygame.image.load("rule.png").convert_alpha()
    # sounds
    bounce = pygame.mixer.Sound("bouncing.wav")
    extras_pointSound = pygame.mixer.Sound("basket.wav")

    def getPoleY(baseY):
        return random.randrange(300, baseY - 200)

    def moving_base(baseX, baseY, base):
        screen.blit(base, (baseX, baseY))
        screen.blit(base, (baseX + width, baseY))

    def collision(poleX, poleY, ballX, ballY):
        if (ballX >= poleX and ballX <= poleX + 50 and ballY > poleY):
            return True

        elif (ballY < -10):
            return True

        return False

    def ScreenText(text, color, x, y, size, style, bold=False, itallic=False):
        font = pygame.font.SysFont(style, size, bold=bold, italic=itallic)
        screen_text = font.render(text, True, color)
        screen.blit(screen_text, (x, y))

    def random_basket(poleY, baseY):
        return random.randrange(poleY + 100, baseY - 100)

    def getHighestScore():
        with open("highest score.txt", "r") as f:
            return f.read()


    def rule_game():
        gd.blit(rule, (0, 0))
        game_over = False
        while game_over == False:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_KP_ENTER:
                        game_entro()
            pygame.display.update()


    def mutton(x_button, y_button, mess_b):
        pygame.draw.rect(gd, black, [x_button, y_button, 115, 50])
        Message(50, mess_b, x_button, y_button)
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        if x_button < mouse[0] < x_button + 100 and y_button < mouse[1] < y_button + 30:
            pygame.draw.rect(gd, grey, [x_button, y_button, 115, 50])
            Message(50, mess_b, x_button, y_button)
            if click == (1, 0, 0) and mess_b == "PLAY":
                main()
            elif click == (1, 0, 0) and mess_b == "QUIT":
                Welcome()
            elif click == (1, 0, 0) and mess_b == "RULES":
                rule_game()

    def game_entro():
            intro = False
            while intro == False:
                gd.blit(background, (0, 0))
                mutton(500, 300, "PLAY")
                mutton(1000, 300, "QUIT")
                mutton(750, 200, "RULES")
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        Welcome()

                pygame.display.update()

    def main():
        gameOn = True
        baseX = 0
        baseY = heigth -60
        ballX = 120
        ballY = baseY - 60
        gravity = 10
        bouncing = 25
        poleX = 400
        poleY = getPoleY(baseY)
        baseX_vel = 0
        poleX_vel = 0
        score = 0
        speed = 0
        gameOver = False
        basketY = random_basket(poleY, baseY)
        basket_score = 0
        score = 0
        speed_accelerating = False
        gameSpeed = 0

        try:
            highestScore = int(getHighestScore())
        except:
            highestScore = 0







        while gameOn:
            # taking event
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    gameOn = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        if (gameOver == False):
                            gameSpeed = 0.001
                            bouncing = 25
                            speed = 5
                            baseX_vel = int(speed)
                            poleX_vel = int(speed)

            basketX = poleX + 35
            screen.blit(background, (0, 0))
            screen.blit(basket, (basketX, basketY))
            screen.blit(pole, (poleX, poleY))
            moving_base(baseX, baseY, base)
            screen.blit(basketball, (ballX, ballY))

            # bouncing
            ballY -= bouncing
            bouncing -= 1
            ballY += gravity
            if (ballY > baseY - 20):
                pygame.mixer.Sound.play(bounce)
                bouncing = 25

            # moving pole
            poleX += -poleX_vel
            if (poleX < -100):
                poleX = width + 10
                poleY = getPoleY(baseY)

            # moving base
            baseX += -baseX_vel
            if (baseX <= -width):
                baseX = 0

            # collision of basketball
            gameOver = collision(poleX, poleY, ballX, ballY)
            if (gameOver):
                speed = 0
                bouncing = 0
                gravity = 0
                baseX_vel = 0
                poleX_vel = 0
                gameOver = True

                ScreenText("Game Over", red, 600, 300, 60, "Arial", bold=True)
                ScreenText("Click X to exit ", black, 600, 400, 40, "Arial", bold=True)
                pygame.display.update()
                clock.tick(1)

                game_entro()

            # ball into the basket
            if (ballX + basketball.get_width() >= basketX and ballX <= basketX + basket.get_width()
                    and ballY > basketY and ballY <= basketY + basket.get_height()):
                pygame.mixer.Sound.play(extras_pointSound)
                basket_score += 100

            # accelerating
            speed += gameSpeed
            # speeding up score
            score += int(speed)

            # displaying score
            ScreenText(f"Score {score}", black, 10, 40, size=20, style="Calibri")
            ScreenText(f"bakset score {basket_score}", black, 10, 10, size=20, style="Calibri")

            # checking highest Score
            if (highestScore < score):
                highestScore = score
            with open("highest score.txt", "w") as f:
                f.write(str(highestScore))

            ScreenText(f"Highest score {highestScore}", red, width - 200, 10, size=14, style="Calibri")

            pygame.display.update()
            clock.tick(fps)

    if __name__ == "__main__":
        game_entro()


def XO():


    def next_turn(row, column):

        global player

        if buttons[row][column]['text'] == "" and check_winner() is False:

            if player == players[0]:

                buttons[row][column]['text'] = player

                if check_winner() is False:
                    player = players[1]
                    label.config(text=(players[1] + " turn"))

                elif check_winner() is True:
                    label.config(text=(players[0] + " wins"))

                elif check_winner() == "Tie":
                    label.config(text="Tie!")

            else:

                buttons[row][column]['text'] = player

                if check_winner() is False:
                    player = players[0]
                    label.config(text=(players[0] + " turn"))

                elif check_winner() is True:
                    label.config(text=(players[1] + " wins"))

                elif check_winner() == "Tie":
                    label.config(text="Tie!")

    def check_winner():

        for row in range(3):
            if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
                buttons[row][0].config(bg="red")
                buttons[row][1].config(bg="red")
                buttons[row][2].config(bg="red")
                return True

        for column in range(3):
            if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
                buttons[0][column].config(bg="red")
                buttons[1][column].config(bg="red")
                buttons[2][column].config(bg="red")
                return True

        if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
            buttons[0][0].config(bg="red")
            buttons[1][1].config(bg="red")
            buttons[2][2].config(bg="red")
            return True

        elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
            buttons[0][2].config(bg="red")
            buttons[1][1].config(bg="red")
            buttons[2][0].config(bg="red")
            return True

        elif empty_spaces() is False:

            for row in range(3):
                for column in range(3):
                    buttons[row][column].config(bg="green")
            return "Tie"

        else:
            return False

    def empty_spaces():

        spaces = 9

        for row in range(3):
            for column in range(3):
                if buttons[row][column]['text'] != "":
                    spaces -= 1

        if spaces == 0:
            return False
        else:
            return True

    def new_game():

        global player

        player = random.choice(players)

        label.config(text=player + " turn")

        for row in range(3):
            for column in range(3):
                buttons[row][column].config(text="", bg="#F0F0F0")

    window = Tk()
    window.title("TIC-TAC-TOE")
    players = ["X", "O"]
    player = random.choice(players)
    buttons = [[0, 0, 0],
               [0, 0, 0],
               [0, 0, 0]]

    label = Label(text=player + " turn", font=('consolas', 40))
    label.pack(side="top")

    reset_button = Button(text="restart", font=('consolas', 20), command=new_game)
    reset_button.pack(side="top")

    frame = Frame(window)
    frame.pack()

    for row in range(3):
        for column in range(3):
            buttons[row][column] = Button(frame, text="", font=('consolas', 40), width=5, height=2,
                                          command=lambda row=row, column=column: next_turn(row, column))
            buttons[row][column].grid(row=row, column=column)

    window.mainloop()



def button2(x_button, y_button, mess):
    pygame.draw.rect(ad, black, [x_button, y_button, 275, 50])
    Message(50, mess, x_button+5, y_button + 10)
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x_button < mouse[0] < x_button + 250 and y_button < mouse[1] < y_button + 50:
        pygame.draw.rect(ad, grey, [x_button, y_button, 275, 50])
        Message(50, mess, x_button, y_button)


        if click == (1, 0, 0) and mess == "BASKET BALL":
            Basket()

        elif click == (1,0,0) and mess == "Start":
            Welcome()
        elif click == (1,0,0) and mess == "Quit":
            pygame.quit
            quit()


 
def button4(x_button, y_button, mess):
    pygame.draw.rect(ad, black, [x_button, y_button, 250, 50])
    Message(50, mess, x_button+10, y_button + 10)
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x_button < mouse[0] < x_button + 250 and y_button < mouse[1] < y_button + 50:
        pygame.draw.rect(ad, grey, [x_button, y_button, 250, 50])
        Message(50, mess, x_button, y_button)

        if click == (1, 0, 0) and mess == "ROAD RAGE":
            Car()


def Button3(x_button, y_button, mess):
        pygame.draw.rect(ad, black, [x_button, y_button, 250, 50])
        Message(50, mess, x_button+5, y_button+10)
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        if x_button < mouse[0] < x_button + 250 and y_button < mouse[1] < y_button + 50:
            pygame.draw.rect(ad, grey , [x_button, y_button, 250, 50])
            Message(50, mess, x_button, y_button)


            if click == (1, 0, 0) and mess == "TIC-TAC-TOE":
                XO()




def Button5(x_button, y_button, mess):
    pygame.draw.rect(ad, black, [x_button, y_button, 150, 50])
    Message(50, mess, x_button + 15, y_button + 10)
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x_button < mouse[0] < x_button + 150 and y_button < mouse[1] < y_button + 50:
        pygame.draw.rect(ad, grey, [x_button, y_button, 150, 50])
        Message(50, mess, x_button, y_button)

        if click == (1, 0, 0) and mess == "START":
            Welcome()

        elif click == (1,0,0) and mess == "QUIT":
            pygame.quit
            quit()

        elif click == (1, 0, 0) and mess == "<- BACK":
            Game_()

def Welcome():
    intro = False
    while intro == False:
        gd.blit(home, (0, 0))
        button4(350, 400, "ROAD RAGE")
        button2(1000, 400, "BASKET BALL")
        Button3(650, 600, "TIC-TAC-TOE")
        Button5(0,0,"<- BACK")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()


        pygame.display.update()





def Game_():
    intro = False
    while intro == False:

        gd.blit(home,(0,0))
        Button5(700,400,"START")
        Button5(700,600,"QUIT")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        pygame.display.update()

Game_()
