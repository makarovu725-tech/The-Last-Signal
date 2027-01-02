from irclasses.entities import Bullet


class Weapon:
    def __init__(self, owner, bullets, bullet_texture, bullet_speed, damage, fire_rate):
        if fire_rate <= 0:
            raise ValueError("fire_rate должен быть больше нуля")
        self.owner = owner
        self.bullets = bullets
        self.bullet_texture = bullet_texture
        self.bullet_speed = bullet_speed
        self.damage = damage
        self.fire_rate = fire_rate
        self.shoot_timer = 0

    def shoot(self, target_x, target_y):
        if self.shoot_timer > 0:
            return
        if self.shoot_timer == 0:
            bullet = Bullet(
            self.bullet_texture,
            center_x=self.owner.center_x,
            center_y=self.owner.center_y,
            speed=self.bullet_speed,
            damage=self.damage,
            owner=self.owner)
            bullet.set_direction(target_x, target_y)
            self.bullets.append(bullet)
            self.shoot_timer = 1 / self.fire_rate
            

    def update(self, delta_time):
        self.shoot_timer = max(0, self.shoot_timer - delta_time)