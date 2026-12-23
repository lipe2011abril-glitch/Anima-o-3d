
import pygame
import random
import math

pygame.init()

# =====================================
# CONFIGURACAO
# =====================================

W, H = 600, 1000

tela = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
TW, TH = tela.get_size()

clock = pygame.time.Clock()

ESC = min(TW/W, TH/H)
SW, SH = int(W*ESC), int(H*ESC)
OX, OY = (TW-SW)//2, (TH-SH)//2

canvas = pygame.Surface((W,H), pygame.SRCALPHA)
fundo = pygame.Surface((W,H))

# =====================================
# CORES
# =====================================

VERMELHO = (195, 8, 48)
ROSA = (230, 28, 68)
VINHO = (115, 0, 35)
VERDE = (65, 130, 35)
BRANCO = (250, 250, 250)

# =====================================
# PETALAS
# =====================================

def petala(cx, cy, ang, comprimento, largura, cor):

    pontos = []

    a = math.radians(ang)

    ux = math.cos(a)
    uy = math.sin(a)

    vx = -uy
    vy = ux

    for i in range(25):

        t = i/24
        larg = (math.sin(math.pi*t)**0.72)*largura/2
        larg *= (0.65+0.35*t)

        px = cx+ux*comprimento*t
        py = cy+uy*comprimento*t

        pontos.append((
            int(px+vx*larg),
            int(py+vy*larg)
        ))

    for i in range(24,-1,-1):

        t = i/24
        larg = (math.sin(math.pi*t)**0.72)*largura/2
        larg *= (0.65+0.35*t)

        px = cx+ux*comprimento*t
        py = cy+uy*comprimento*t

        pontos.append((
            int(px-vx*larg),
            int(py-vy*larg)
        ))

    pygame.draw.polygon(canvas,cor,pontos)

    pygame.draw.line(
        canvas,
        (255,110,135),
        (int(cx),int(cy)),
        (int(cx+ux*comprimento*0.8),
         int(cy+uy*comprimento*0.8)),
        2
    )


# =====================================
# LIRIOS
# =====================================

def lirio(x,y,tamanho,rot=0):

    cores = [
        (205,10,48),
        (230,25,65),
        (180,5,40),
        (220,20,58),
        (195,8,50),
        (240,45,80)
    ]

    for i in range(6):

        petala(
            x,y,rot+i*60,
            tamanho,
            tamanho*0.52,
            cores[i]
        )

    for i in range(3):

        petala(
            x,y,rot+30+i*120,
            tamanho*0.72,
            tamanho*0.40,
            (240,35,75)
        )

    pygame.draw.circle(
        canvas,(95,0,25),(x,y),5
    )

    for i in range(6):

        ang = math.radians(rot+i*60)

        ex = x+math.cos(ang)*tamanho*0.35
        ey = y+math.sin(ang)*tamanho*0.35

        pygame.draw.line(
            canvas,(255,195,110),
            (x,y),(int(ex),int(ey)),3
        )

        pygame.draw.circle(
            canvas,(255,205,100),
            (int(ex),int(ey)),4
        )


# =====================================
# ROSAS
# =====================================

def rosa(x,y,r):

    for camada in range(3):

        raio = r*(1-camada*0.22)

        for i in range(8):

            ang = i*math.pi/4+camada*0.3

            px = x+math.cos(ang)*raio*0.35
            py = y+math.sin(ang)*raio*0.35

            pygame.draw.ellipse(
                canvas,
                (175+camada*20,5,45+camada*8),
                (int(px-raio*0.35),
                 int(py-raio*0.48),
                 int(raio*0.7),
                 int(raio*0.95))
            )

    pygame.draw.circle(
        canvas,(100,0,25),(x,y),int(r*0.23)
    )


# =====================================
# FLORES BRANCAS
# =====================================

def flor_branca(x,y,tamanho=5):

    for i in range(5):

        ang = i*math.pi*2/5

        px = x+math.cos(ang)*tamanho
        py = y+math.sin(ang)*tamanho

        pygame.draw.circle(
            canvas,BRANCO,
            (int(px),int(py)),
            tamanho//2+2
        )

    pygame.draw.circle(
        canvas,(255,220,175),(x,y),2
    )


# =====================================
# FOLHAS
# =====================================

def folha(x,y,ang,tamanho):

    a = math.radians(ang)

    ux = math.cos(a)
    uy = math.sin(a)

    vx = -uy
    vy = ux

    pontos = []

    for i in range(17):

        t = i/16
        larg = math.sin(math.pi*t)*tamanho*0.22

        pontos.append((
            int(x+ux*t*tamanho+vx*larg),
            int(y+uy*t*tamanho+vy*larg)
        ))

    for i in range(16,-1,-1):

        t = i/16
        larg = math.sin(math.pi*t)*tamanho*0.22

        pontos.append((
            int(x+ux*t*tamanho-vx*larg),
            int(y+uy*t*tamanho-vy*larg)
        ))

    pygame.draw.polygon(canvas,(55,120,30),pontos)


# =====================================
# MONTAGEM DO BUQUE
# =====================================

for i in range(15):

    x = 190+i*16

    pygame.draw.line(
        canvas,(55,105,30),
        (x,610),
        (300+random.randint(-65,65),950),
        5
    )

folha(170,550,-125,120)
folha(420,540,-55,130)
folha(210,610,120,100)
folha(390,620,55,120)

# Papel preto
pygame.draw.polygon(
    canvas,(5,6,14),
    [(90,300),(510,280),(570,700),
     (300,850),(30,700)]
)

pygame.draw.polygon(
    canvas,(17,18,30),
    [(90,300),(300,420),(30,700)]
)

pygame.draw.polygon(
    canvas,(10,11,22),
    [(510,280),(300,420),(570,700)]
)

# Lírios
lirio(145,390,95,15)
lirio(265,350,105,35)
lirio(415,430,95,75)
lirio(175,555,100,10)
lirio(330,590,90,40)
lirio(90,515,75,5)

# Botões verdes
for x,y in [
    (110,290),(280,250),(390,285),
    (475,450),(80,455),(450,540)
]:

    pygame.draw.ellipse(
        canvas,(105,165,45),
        (x-12,y-40,24,80)
    )

    pygame.draw.ellipse(
        canvas,(165,195,70),
        (x-5,y-35,10,65)
    )

# Rosas
rosa(390,410,42)
rosa(125,620,38)
rosa(300,690,38)

# Flores brancas
random.seed(30)

grupos = [
    (230,300,65),
    (420,350,50),
    (165,490,55),
    (385,650,55),
    (270,750,50)
]

for gx,gy,raio in grupos:

    for i in range(45):

        x = gx+random.randint(-raio,raio)
        y = gy+random.randint(-raio,raio)

        flor_branca(x,y,random.randint(3,5))

# Laço
pygame.draw.polygon(
    canvas,(120,0,40),
    [(270,790),(160,740),(190,850),(280,880)]
)

pygame.draw.polygon(
    canvas,(145,5,50),
    [(310,790),(430,740),(395,860),(305,880)]
)

pygame.draw.ellipse(
    canvas,(155,5,55),
    (250,765,100,75)
)

pygame.draw.polygon(
    canvas,(110,0,35),
    [(270,820),(210,1000),(270,970),(315,820)]
)

# =====================================
# PARTICULAS
# =====================================

PASSO = 3

alvos = []

for y in range(0,H,PASSO):

    for x in range(0,W,PASSO):

        cor = canvas.get_at((x,y))

        if cor.a > 30:

            alvos.append((
                x,y,
                cor.r,cor.g,cor.b
            ))

random.shuffle(alvos)

def origem():

    lado = random.randint(0,3)

    if lado == 0:
        return random.randint(0,W),-random.randint(30,250)

    if lado == 1:
        return random.randint(0,W),H+random.randint(30,250)

    if lado == 2:
        return -random.randint(30,250),random.randint(0,H)

    return W+random.randint(30,250),random.randint(0,H)


particulas = []

for a in alvos:

    x,y = origem()

    particulas.append([
        float(x),float(y),
        a[0],a[1],
        (a[2],a[3],a[4]),
        random.uniform(0.055,0.10),
        random.choice([1,2,2])
    ])

# =====================================
# ESTRELAS
# =====================================

estrelas = []

for i in range(70):

    estrelas.append([
        random.randint(0,W),
        random.randint(0,H),
        random.randint(1,2)
    ])

# =====================================
# PREPARAR ESCALA
# =====================================

imagem_final = pygame.Surface((SW,SH))

# =====================================
# ANIMACAO OTIMIZADA
# =====================================

inicio = pygame.time.get_ticks()

rodando = True

while rodando:

    clock.tick(30)

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                rodando = False

        if evento.type == pygame.MOUSEBUTTONDOWN:
            rodando = False

    fundo.fill((3,4,17))

    tempo = pygame.time.get_ticks()-inicio

    # Estrelas
    for e in estrelas:

        pygame.draw.circle(
            fundo,(85,85,125),
            (e[0],e[1]),e[2]
        )

    # Quantidade de partículas
    quantidade = min(
        len(particulas),
        int(tempo*5)
    )

    # Movimento
    for p in particulas[:quantidade]:

        dx = p[2]-p[0]
        dy = p[3]-p[1]

        if abs(dx)>0.7 or abs(dy)>0.7:

            p[0] += dx*p[5]
            p[1] += dy*p[5]

        else:

            p[0] = p[2]
            p[1] = p[3]

        pygame.draw.circle(
            fundo,p[4],
            (int(p[0]),int(p[1])),
            p[6]
        )

    # Brilhos reduzidos
    if quantidade:

        for i in range(5):

            p = particulas[random.randrange(quantidade)]

            pygame.draw.circle(
                fundo,(255,210,225),
                (int(p[0]),int(p[1])),2
            )

    # Redimensionar apenas uma vez por quadro
    pygame.transform.scale(
        fundo,(SW,SH),imagem_final
    )

    tela.fill((0,0,0))
    tela.blit(imagem_final,(OX,OY))

    pygame.display.flip()

pygame.quit()
