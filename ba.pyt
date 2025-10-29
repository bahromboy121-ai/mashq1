from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import NumericProperty, ObjectProperty
from kivy.clock import Clock
from random import randint


class Bullet(Widget):
    def move(self):
        self.y += 10


class Enemy(Widget):
    def fall(self):
        self.y -= 5


class Player(Widget):
    pass


class GameScreen(Widget):
    score = NumericProperty(0)
    player = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_interval(self.update, 1.0 / 60.0)
        Clock.schedule_interval(self.spawn_enemy, 1.5)
        self.enemies = []
        self.bullets = []

    def on_touch_down(self, touch):
        bullet = Bullet()
        bullet.center_x = self.player.center_x
        bullet.y = self.player.top
        self.add_widget(bullet)
        self.bullets.append(bullet)

    def spawn_enemy(self, dt):
        enemy = Enemy()
        enemy.x = randint(0, self.width - enemy.width)
        enemy.top = self.height
        self.add_widget(enemy)
        self.enemies.append(enemy)

    def update(self, dt):
        for bullet in self.bullets[:]:
            bullet.move()
            if bullet.y > self.height:
                self.remove_widget(bullet)
                self.bullets.remove(bullet)

        for enemy in self.enemies[:]:
            enemy.fall()
            if enemy.y < 0:
                self.remove_widget(enemy)
                self.enemies.remove(enemy)

            for bullet in self.bullets[:]:
                if bullet.collide_widget(enemy):
                    self.remove_widget(enemy)
                    self.enemies.remove(enemy)
                    self.remove_widget(bullet)
                    self.bullets.remove(bullet)
                    self.score += 1


class ShooterApp(App):
    def build(self):
        return GameScreen()


if __name__ == '__main__':
    ShooterApp().run()
