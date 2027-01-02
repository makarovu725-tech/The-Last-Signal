class Weapon:
    def __init__(self, owner, bullets, bullet_texture, bullet_speed, damage, fire_rate):
        self.owner = owner
        self.bullets = bullets
        self.bullet_texture = bullet_texture
        self.bullet_speed = bullet_speed
        self.damage = damage
        self.fire_rate = fire_rate
        self.shoot_timer = 0

    def shoot(self, target_x, target_y):
        pass

    def update(self, delta_time):
        self.shoot_timer = max(0, self.shoot_timer - delta_time)