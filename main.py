# Import neceasary Libraries
import pygame
#Initialize required modules
pygame.init()
#Setup windown geometry
screen = pygame.display.set_mode((400,500))

#Create a loop to run the game till it is quit by the user
done = False

while not done:

    #Create the event queue
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    
    #Make the changes visible
    pygame.display.flip()