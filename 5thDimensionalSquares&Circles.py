import pygame,random,math,time
pygame.init()
W,H = 1000,700
s = pygame.display.set_mode((W,H))
clk = pygame.time.Clock()
t0=time.time()
fade = pygame.Surface((W,H))
fade.fill((0,0,0))
fade.set_alpha(8)
DIM = 16
verts = []
for i in range(1<<4):
    base = [-1 if (i>>b) & 1 == 0 else 1 for b in range(4)]
    extra = [random.uniform(-1,1) for _ in range(DIM-4)]
    verts.append(base + extra)
angles = [0]*DIM
pulse = 0
while True:
    dt = clk.tick(60)/1000
    t = time.time() - t0
    if t > 15: pygame.quit();exit()
    for e in pygame.event.get():
     if e.type == pygame.QUIT:pygame.quit();exit()
    s.blit(fade,(0,0))
    pulse += dt*2.2
    for i in range(DIM):
       angles[i] += dt*(0.4+i*0.11)
    proj = []
    for v in verts:
       nv = v[:]
       for d in range(0,DIM-1,2):
          a = angles[d]
          x = nv[d]; y = nv[d+1]
          nv[d] = x*math.cos(a)-y*math.sin(a)
          nv[d+1] = x*math.sin(a)+ y*math.cos(a)
    depth = sum(nv[4:])*0.3
    scale = 220 + depth * 140 + math.sin(pulse)*60
    px = W/2 + nv[0]*scale
    py = H/2 + nv[1]*scale
    proj.append((px,py,depth))
    for i in range(len(proj)):
       x1, y1, _ = proj[i]
       for j in range(i+1, len(proj)):
          if bin(i^j).count("1") == 1:
            x2,y2,_=proj[j]
            col=(255,255,255) if random.random()< 0.02 else (0,255,0)
            pygame.draw.line(s,col,(x1,y1),(x2,y2),1)
    for x,y,d in proj:
      size = 3 + abs(math.sin(pulse+d))*5
      col =(255,255,255) if random.random() < 0.015 else (0,255,0)
      pygame.draw.rect(s,col,(x-size/2,y-size/2,size,size))
    if t > 8:
       for x,y,d in proj:
          r = abs(math.sin(pulse*2+d))*180
          pygame.draw.circle(s,(0,255,0),(int(x),int(y)),int(r),1)
    pygame.display.flip()