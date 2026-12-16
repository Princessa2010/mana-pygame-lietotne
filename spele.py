
import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI  ---
PLATUMS = 800
AUGSTUMS = 600
FONA_KRASA = (51, 0, 102)        #violets
SPELETAJA_KRASA = (50, 200, 120) # Zaļš spēlētājs
MONETAS_KRASA = (255, 215, 0)    # Zelta monēta
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
ATRUMS = 7                       # Spēlētāja kustības ātrums

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Nokēri haosu")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)

# Spēlētājs un monēta kā taisnstūri: (x, y, platums, augstums)
speletajs = pygame.Rect(280, 180, 40, 40)
moneta_att = pygame.image.load("sss.png")
moneta_att = pygame.transform.scale(moneta_att, (40, 40))
moneta = moneta_att.get_rect()
moneta.x = 280
moneta.y = 180
punkti = 0

# Krītošais objekts
ienaidnieks = pygame.Rect(400, 0, 35, 35)
IENAIDNIEKA_KRASA = (255, 0, 0)
IENAIDNIEKA_ATRUMS = 5

speletaja_dzive = True

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    speletaja_dzive = 1

    # A) Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # B) Spēlētāja kustība ar bultiņām (un loga robežu pārbaude)
    taustini = pygame.key.get_pressed()
    if taustini[pygame.K_LEFT] and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS
    if taustini[pygame.K_UP] and speletajs.top > 0:
        speletajs.y -= ATRUMS
    if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    # Krītošā objekta kustība
    ienaidnieks.y += IENAIDNIEKA_ATRUMS

    if ienaidnieks.top > AUGSTUMS:
        ienaidnieks.y = 0
        ienaidnieks.x = random.randint(0, PLATUMS - 35)

    # Sadursmes pārbaude
    if speletajs.colliderect(ienaidnieks):
        speletaja_dzive = speletaja_dzive - 1

    # C) Sadursmes pārbaude: vai spēlētājs pieskārās monētai?
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 45)

    if punkti >= 20:
        uzvara = fonts.render("Tu uzvarēji!", True, (250, 15, 0))
        ekrans.blit(uzvara, (300, 280))
        pygame.display.flip()
        pygame.time.wait(2000)
        darbojas = False
        
    # D) Zīmēšana uz ekrāna
    ekrans.fill(FONA_KRASA)
    pygame.draw.rect(ekrans, SPELETAJA_KRASA, speletajs)
    ekrans.blit(moneta_att, moneta)
    pygame.draw.rect(ekrans, IENAIDNIEKA_KRASA, ienaidnieks)

    teksts = fonts.render(f"Punkti: {punkti}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))

    if speletaja_dzive == 0:
        beigu_teksts = fonts.render("Tu zaudēji!", True, (250, 15, 0)) 
        beigu_teksts = fonts.render("Tu zaudeji!", True, (255, 0, 0))
        ekrans.blit(beigu_teksts, (300, 280))
        pygame.display.flip()
        pygame.time.wait(2000)
        darbojas = False

    pygame.display.flip()
    pulkstenis.tick(60)  # 60 kadri sekundē (FPS)

pygame.quit()
