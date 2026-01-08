'''Reproduce el clásico juego de arcade Pong. Para ello puedes usar el módulo "turtle" para
crear los componentes del juego y detectar las colisiones de la pelota con las paletas de los
jugadores. También puedes definir una serie de asignaciones de teclas para establecer los
controles del usuario para las paletas de los jugadores izquierda y derecha.'''

import turtle


'''CONFIGURACIÓN DE LA VENTANA'''

# - Crear ventana
screen = turtle.Screen()

# - Establecer título, fondo y tamaño

screen.title("Pong - Manuel")
screen.bgcolor("black")
screen.setup(width=800, height=600)

# Desactivar animación automática para que el juego sea fluido
screen.tracer(0)



'''PALETAS DEL JUEGO'''

# Paleta izquierda
left_pad = turtle.Turtle()
left_pad.speed(0)            # velocidad de animación (0 = máxima)
left_pad.shape("square")
left_pad.color("white")
left_pad.shapesize(stretch_wid=5, stretch_len=1)   # 5 de alto, 1 de ancho
left_pad.penup()
left_pad.goto(-350, 0)       # posición inicial

# Paleta derecha
right_pad = turtle.Turtle()
right_pad.speed(0)
right_pad.shape("square")
right_pad.color("white")
right_pad.shapesize(stretch_wid=5, stretch_len=1)
right_pad.penup()
right_pad.goto(350, 0)



'''CREAR PELOTA'''

ball = turtle.Turtle()
ball.speed(1)               # animación instantánea (no la velocidad del juego)
ball.shape("circle")
ball.color("white")
ball.penup()                # que no deje rastro
ball.goto(0, 0)             # posición inicial en el centro

# Velocidad de movimiento por frame (dx, dy)
# Números pequeños funcionan bien; puedes ajustarlos para acelerar/ralentizar
ball.dx = 2.5
ball.dy = 2.5


'''CREAR MARCADOR'''

score_left = 0
score_right = 0

scoreboard = turtle.Turtle()
scoreboard.speed(0)
scoreboard.color("white")
scoreboard.penup()
scoreboard.hideturtle()
scoreboard.goto(0, 260)   # parte superior centrada
scoreboard.write("0    0", align="center", font=("Courier", 32, "bold"))



'''5) FUNCIONES DE MOVIMIENTO'''

def left_pad_up():
    y = left_pad.ycor()   # obtener coordenada Y actual
    if y < 250:           # límite superior
        left_pad.sety(y + 20)

def left_pad_down():
    y = left_pad.ycor()
    if y > -250:          # límite inferior
        left_pad.sety(y - 20)

def right_pad_up():
    y = right_pad.ycor()
    if y < 250:
        right_pad.sety(y + 20)

def right_pad_down():
    y = right_pad.ycor()
    if y > -250:
        right_pad.sety(y - 20)



'''6. CONTROLES DEL TECLADO'''

screen.listen()  # escuchar teclado

# Controles paleta izquierda (W / S)
screen.onkeypress(left_pad_up, "a")
screen.onkeypress(left_pad_down, "z")

# Controles paleta derecha (Up / Down)
screen.onkeypress(right_pad_up, "l")
screen.onkeypress(right_pad_down, ",")


''' 7. MOVIMIENTO DE PELOTA Y REBOTES EN PAREDES'''

def move_ball():
    global score_left, score_right

    # mover pelota
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # rebote en borde superior
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1

    # rebote en borde inferior
    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1
   

    # Punto para derecha (la pelota salió por la derecha → punto jugador izquierdo)
    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1

        score_left += 1

        scoreboard.clear()
        scoreboard.write(f"{score_left}    {score_right}", align="center",
                        font=("Courier", 32, "bold"))

    # Punto para izquierda (salió por la izquierda → punto jugador derecho)
    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1

        score_right += 1

        scoreboard.clear()
        scoreboard.write(f"{score_left}    {score_right}", align="center",
                        font=("Courier", 32, "bold"))


    # --- COLISIÓN CON PALETA DERECHA ---
    if (340 < ball.xcor() < 350) and \
    (right_pad.ycor() - 50 < ball.ycor() < right_pad.ycor() + 50):
        ball.setx(340)
        ball.dx *= -1   # invertir dirección
        ball.dx *= 1.05

    # --- COLISIÓN CON PALETA IZQUIERDA ---
    if (-350 < ball.xcor() < -340) and \
    (left_pad.ycor() - 50 < ball.ycor() < left_pad.ycor() + 50):
        ball.setx(-340)
        ball.dx *= -1
        ball.dx *= 1.05



''' 8. LOOP PRINCIPAL'''

while True:
    try:
        screen.update()
        move_ball()
    except turtle.Terminator:
        break




