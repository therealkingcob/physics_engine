#all the calculations

from ball import Ball


ball1 = Ball(200, 200, 5, 0 ,0 ,0 ,20)

balls = []

balls.append(ball1)

def calculate():
    

    for ball in balls:
        ball.update()

    vals = []

    for ball in balls:
        vals.append((ball.x_pos, ball.y_pos))

    return vals