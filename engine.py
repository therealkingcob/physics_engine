#all the calculations

from ball import Ball


ball1 = Ball(200, 200, 0, 5 ,1 ,0 ,20)

ball2 = Ball(100, 100, 0, 5 ,1 ,0 ,20)


balls = []

balls.append(ball1)
balls.append(ball2)

def calculate():
    

    for ball in balls:
        ball.update()
        if(ball.x_pos < 0 + ball.radius):
            ball.wall("l")
        if(ball.x_pos > 1280 - ball.radius/2):
            ball.wall("r")
        if(ball.y_pos < 0 + ball.radius):
            ball.wall("t")
        if(ball.y_pos > 720):
            ball.wall("b")
        

    vals = []

    for ball in balls:
        vals.append((ball.x_pos, ball.y_pos))

    return vals