from pygame import *
from random import randint


img_fon = "fon.webp" #фон игры
img_r1 = "r111.jpg" #raketka
img_r2 = "r222.jpg" #raketka2
img_m = "mmm.jpg" #мяч
 

class GameSprite(sprite.Sprite):
#конструктор класса
  def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
      #вызываем конструктор класса (Sprite):
      sprite.Sprite.__init__(self)
      #каждый спрайт должен хранить свойство image - изображение
      self.image = transform.scale(image.load(player_image), (size_x, size_y))
      self.speed = player_speed
      #каждый спрайт должен хранить свойство rect - прямоугольник, в который он вписан
      self.rect = self.image.get_rect()
      self.rect.x = player_x
      self.rect.y = player_y
#метод, отрисовывающий героя на окне
  def reset(self):
      window.blit(self.image, (self.rect.x, self.rect.y))
#класс главного игрока
class Player(GameSprite):
  #метод для управления спрайтом стрелками клавиатуры
   def update(self):
       keys = key.get_pressed()
       if keys[K_LEFT] and self.rect.y > 5:
           self.rect.y -= self.speed
       if keys[K_RIGHT] and self.rect.y < win_width - 80:
           self.rect.y += self.speed
 
class M(GameSprite):
  #движение врага
  def update(self):
      self.rect.y += self.speed
      global lost
      #исчезает, если дойдёт до края экрана
      if self.rect.y > win_height:
          self.rect.x = randint(80, win_width - 80)
          self.rect.y = 0
          lost = lost + 1






#создаём окошко
win_width = 700
win_height = 500
display.set_caption("PingPong")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_fon), (win_width, win_height))

r1 = Player(img_r1, 5, win_height - 100, 80, 100, 10)
r2 = Player(img_r2, 5, win_height - 100, 80, 100, 10)
m = M(img_m, randint(0, win_width - 0), randint(-40, 30), 80, 50, randint(1, 3))

#переменная "игра закончилась": как только там True, в основном цикле перестают работать спрайты
finish = False







clock = time.Clock()
run = True

while run:
   #событие нажатия на кнопку “Закрыть”
    for e in event.get():
        if e.type == QUIT:
            run = False

 
   #сама игра: действия спрайтов, проверка правил игры, перерисовка
    if not finish:
        #обновляем фон
        window.blit(background,(0,0))
    
    
        #производим движения спрайтов
        # fon.update()
        m.update()
        r1.update()
        r2.update()
    
    
        #обновляем их в новом местоположении при каждой итерации цикла
        # fon.reset()
        # m.draw(window)
        r1.draw(window)
        r2.draw(window)
 

    clock.tick(60)


