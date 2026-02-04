import turtle
import random 
import time
from PIL import Image  

WIDTH, HEIGHT = 500, 500
COLORS = ['red', 'green', 'blue', 'orange', 'yellow', 'pink', 'purple', 'brown', 'cyan', 'black']

def resize_unicorn(image_path, size=(40, 40)):
    
    img = Image.open(image_path)
    img = img.resize(size, Image.Resampling.LANCZOS)
    
    img.save("unicorn_small.gif", "GIF")

def get_number_of_races():
    while True:
        racers = input('Enter numarul de racers (2-10): ')
        if racers.isdigit():
            racers = int(racers)
        else:
            print('Inputul nu e numeric...mai incerca!')
            continue
        if 2 <= racers <= 10:
            return racers
        else:
            print('Numarul nu este intre 2 si 10, incearca altceva!')

def race(colors):
    turtles = create_turtles(colors)
    while True:
        for racer in turtles:
            distance = random.randrange(1, 15)
            racer.forward(distance)
            x, y = racer.pos()
            
            if y >= HEIGHT // 2 - 30:
                return colors[turtles.index(racer)]

def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        
        racer.color(color) 
        racer.shape('unicorn_small.gif') 
        racer.penup()
        racer.left(90)
       
        racer.setpos(-WIDTH // 2 + (i + 1) * spacingx, -HEIGHT // 2 + 30)
        racer.pendown()
        turtles.append(racer)
    return turtles

def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title('Unicorn Racing')
    
    
    try:
        resize_unicorn("unicorn.gif") 
        screen.addshape("unicorn_small.gif")
    except:
        print("Eroare: Asigura-te ca ai fisierul 'unicorn.gif' in folder!")
        screen.addshape("turtle") 
    
    return screen 


racers = get_number_of_races()
init_turtle() 
random.shuffle(COLORS)
colors = COLORS[:racers]

winner = race(colors)
print(f"Castigatorul este unicornul care lasa urma: {winner}")

time.sleep(5)
