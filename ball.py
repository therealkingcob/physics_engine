class Ball:
    def __init__ (self, x_pos, y_pos, x_vel, y_vel, x_accel, y_accel, r):
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.x_vel = x_vel
        self.y_vel = y_vel
        self.x_accel = x_accel
        self.y_accel = y_accel
        self.radius = r



    def update(self):
        self.x_vel = self.x_vel+self.x_accel
        self.y_vel = self.y_vel+self.y_accel
        #self.x_pos = self.x_pos + self.x_vel
        #self.y_pos = self.y_pos + self.y_vel

        self.x_pos = self.x_pos + (self.x_vel * 1) + ((1/2)*self.x_accel)
        self.y_pos = self.y_pos + (self.y_vel * 1) + ((1/2)*self.y_accel)


    def wall(self, wall):
        if wall == "r":
            self.x_vel *= -1
            self.x_accel *= -1
        
        if wall == "l":
            self.x_vel *= -1
            self.x_accel *= -1

        if wall == "t":
            self.y_vel *= -1
            self.y_accel *= -1

        if wall == "b":
            self.y_vel *= -1
            self.y_accel *= -1
