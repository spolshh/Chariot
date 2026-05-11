'''
Date: June 20 2022
Developers: Raein, Alex, Maya, Kohl, Karol 
Purpose: to make a game for class
Rev#: 3.4
'''

#import pygame and random libraries
import pygame
import random

# library created by Raein
import colours
# library created by Kohl
import enemy_library
# dimensions library created by Maya
import dimensions


#initialize the pygame engine
pygame.init()

pygame.mixer.init()


#set the screen size
size = [dimensions.SCREEN_WIDTH, dimensions.SCREEN_HEIGHT]
#create screen
screen = pygame.display.set_mode(size)
#set screen caption
pygame.display.set_caption("Chariot")


#load the images used, Maya
background = pygame.image.load("castle.png")
name_image = pygame.image.load("chariot.png").convert()
shield_image = pygame.image.load("shield.png").convert()
loss_screen = pygame.image.load("loss.png").convert()
credits_image = pygame.image.load("credits.png").convert()
instructions_image = pygame.image.load("instructions.png").convert()
# set the colour key on respective images
name_image.set_colorkey(colours.WHITE)
shield_image.set_colorkey(colours.BLACK)

# loads sounds, Raein
background_sound = pygame.mixer.Sound("blindinglights.wav")
kill_sound = pygame.mixer.Sound("kill.wav")
jump_sound = pygame.mixer.Sound("jump.wav")
death = pygame.mixer.Sound("death.wav")
click = pygame.mixer.Sound("click.wav")
victory = pygame.mixer.Sound("victory.wav")

# Sprites
#Alex Mniszek
sprite_stationary = [pygame.image.load("Station-Sheet.png")]

sprite_movement   = [pygame.image.load("movement/Movemrnt1.png"),
                     pygame.image.load("movement/Movemrnt2.png"),
                     pygame.image.load("movement/Movemrnt3.png")]

sprite_jump       = [pygame.image.load("jump/JUMPBWORDS1.png"),
                     pygame.image.load("jump/JUMPBWORDS2.png")]

sprite_attack       = [pygame.image.load("attack/attack1.png"),
                     pygame.image.load("attack/attack2.png"),
                     pygame.image.load("attack/attack3.png")]

sprite_enattack       = [pygame.image.load("enattack/ENattack1.png"),
                        pygame.image.load("enattack/ENattack2.png"),
                        pygame.image.load("enattack/ENattack3.png"),
                        pygame.image.load("enattack/ENattack4.png"),
                        pygame.image.load("enattack/ENattack5.png"),
                        pygame.image.load("enattack/ENattack6.png")]

sprite_endammage      = [pygame.image.load("ENdammage.png")]


#-----Main Menu-----
#By Maya
#CREDITS: baraltech
#https://github.com/baraltech/Menu-System-PyGame
#https://www.youtube.com/watch?v=GMBqjxcKogA&t=54s

# class Button created by Maya
class Button():
  #method that sets up the variables for the buttons
    def __init__(self, image, pos, text_input, font, base_color, hovering_color):
        #image that the button is
        self.image = image
        # x position
        self.x_pos = pos[0]
        # y position
        self.y_pos = pos[1]
        #font of the text on the button
        self.font = font
        #base colour of the text when not hovering over it and hovering colour of text when hovering over it
        self.base_color, self.hovering_color = base_color, hovering_color
        #text of the button
        self.text_input = text_input
        self.text = self.font.render(self.text_input, True, self.base_color)
      #if there is no image for the button, set the text as the image
        if self.image is None:
            self.image = self.text
        #center x and y positions
        self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
        self.text_rect = self.text.get_rect(center=(self.x_pos, self.y_pos))

    #update method
    def update(self, screen):
        #if there is an image display it
        if self.image is not None:
          screen.blit(self.image, self.rect)
        #display the text
        screen.blit(self.text, self.text_rect)

    #check for input method
    def checkForInput(self, position):
      #if mouse position is on button return true
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top,
                                                                                          self.rect.bottom):                                                                        
            return True
        return False

  #change colour method 
    def changeColor(self, position):
      #if mouse position is over button change text to hovering colour
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top,
                                                                                          self.rect.bottom):
            self.text = self.font.render(self.text_input, True, self.hovering_color)
        else:
            self.text = self.font.render(self.text_input, True, self.base_color)

# function to get the font size, Maya
def get_font(size):
  #return the font size
    return pygame.font.Font(None, size)

# play function, Maya
def play():
  #play click sound
  click.play()
  while True:
        #main game
        main()

        #quit if the quit button is pressed
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        #update the screen
        pygame.display.update()

#instructions screen function, Maya
def instructions():
  #play click sound
  click.play()
  while True:
        #get mouse position
        INSTRUCTIONS_MOUSE_POS = pygame.mouse.get_pos()

        #fill screen with white
        screen.fill(colours.WHITE)

        #blit the image of the instructions to the screen
        screen.blit(instructions_image, (0, 0))

        #create the back button using the Button class
        INSTRUCTIONS_BACK = Button(image=None, pos=(400, 550),
                                   text_input="BACK", font=get_font(35), base_color=colours.WHITE, hovering_color=colours.GREEN)

        #call the methods
        INSTRUCTIONS_BACK.changeColor(INSTRUCTIONS_MOUSE_POS)
        INSTRUCTIONS_BACK.update(screen)

      #check for inputs
        for event in pygame.event.get():
            #if they hit quit than quit
            if event.type == pygame.QUIT:
                pygame.quit()
            #if they hit the back button go back to main menu
            if event.type == pygame.MOUSEBUTTONDOWN:
                if INSTRUCTIONS_BACK.checkForInput(INSTRUCTIONS_MOUSE_POS):
                    main_menu()

        #update the screen
        pygame.display.update()

#credits screen function, Maya
def credits():
  #play click sound
  click.play()
  while True:
  #get mouse position
    CREDITS_MOUSE_POS = pygame.mouse.get_pos()

    screen.fill(colours.BLACK)

    screen.blit(credits_image, (0, 0))

    CREDITS_BACK = Button(image=None, pos=(400, 460), text_input="BACK", font=get_font(35), base_color=colours.WHITE, hovering_color=colours.GREEN)

    CREDITS_BACK.changeColor(CREDITS_MOUSE_POS)
    CREDITS_BACK.update(screen)

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
      if event.type == pygame.MOUSEBUTTONDOWN:
        if CREDITS_BACK.checkForInput(CREDITS_MOUSE_POS):
          main_menu()

    #update the screen
    pygame.display.update()

#loss function, Maya
def loss():
  #play death sound
    death.play()
    while True:
      #get mouse position
        LOSS_MOUSE_POS = pygame.mouse.get_pos()
      #fill screen with black
        screen.fill(colours.BLACK)
      #paste the loss screen
        screen.blit(loss_screen, (50, 50))

      #make the retry button
        #RETRY = Button(image=None, pos=(400, 460),
                       #text_input="TRY AGAIN", font=get_font(35), base_color=colours.WHITE, hovering_color=colours.GREEN)

       #call the methods for the button
        #RETRY.changeColor(LOSS_MOUSE_POS)
        #RETRY.update(screen)

       # if event is quit than quit
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            #if they click the retry button bring them back to the main menu
            #if event.type == pygame.MOUSEBUTTONDOWN:
                #if RETRY.checkForInput(LOSS_MOUSE_POS):
                    #main_menu()

        #update the screen
        pygame.display.update()

#main menu function, Maya
def main_menu():
    background_sound.play()
    #background_sound.play()
    while True:
        #paste the background image, logo, and name images
        screen.blit(background, (0, 0))
        screen.blit(name_image, [150, 55])
        screen.blit(shield_image, [250, 60])

        #get the mouse position
        MENU_MOUSE_POS = pygame.mouse.get_pos()

       #create the play button
        PLAY_BUTTON = Button(image=pygame.image.load("button.png"), pos=(400, 300), text_input="Play", font=get_font(30), base_color=colours.WHITE, hovering_color=colours.GREEN)

        #create the instructions button
        INSTRUCTIONS_BUTTON = Button(image=pygame.image.load("button.png"), pos=(400, 360), text_input="Instructions", font=get_font(30), base_color=colours.WHITE, hovering_color=colours.GREEN)

        #create the credits button
        CREDITS_BUTTON = Button(image=pygame.image.load("button.png"), pos=(400, 420), text_input="Credits", font=get_font(30), base_color=colours.WHITE, hovering_color=colours.GREEN)

        #call the function for all three buttons
        for button in [PLAY_BUTTON, INSTRUCTIONS_BUTTON, CREDITS_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(screen)

        #if event is clicking on the quit button, than quit
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            #if they click on the play button call the play function
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    play()
                #if they click on the instructions button call the instructions function
                if INSTRUCTIONS_BUTTON.checkForInput(MENU_MOUSE_POS):
                    instructions()
                #if they click on the credits button call the credits function
                if CREDITS_BUTTON.checkForInput(MENU_MOUSE_POS):
                    credits()
                  
        #update the screen
        pygame.display.update()

# by kohl and alex
class Enemy(pygame.sprite.Sprite):
    """
    This class represents the ball.
    It derives from the "Sprite" class in Pygame.
    """

    def __init__(self, filename):
        """ Constructor. Pass in the color of the block,
        and its size. """

        # Call the parent class (Sprite) constructor
        super().__init__()

        # Create an image of the block, and fill it with a color.
        # This could also be an image loaded from the disk.

        self.image = pygame.image.load(filename).convert()

        
        self.rect = self.image.get_rect()

    def update(self):
      #Move the enemy towards the player
      enemy_change_y = -1 if self.rect.y > player.rect.y else 1
      self.rect.y += enemy_change_y
      enemy_change_x = -1 if self.rect.x > player.rect.x else 1
      self.rect.x += enemy_change_x

      if self.rect.y >= 600 or self.rect.y <= 0:
        enemy_change_y = enemy_change_y * -1
      if self.rect.x >= 800 or self.rect.x <= 0:
        enemy_change_x = enemy_change_x * -1




# class by Raein, attacking by Alex, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Player(pygame.sprite.Sprite):

    # -- Methods
    def __init__(self):
        """ Constructor function """

        # Call the parent's constructor
        super().__init__()

        # Create an image of the block, and fill it with a color.
        # Load sprites from disk
      
        # This could also be an image loaded from the disk.
        self.image = sprite_stationary[0]

        # Set a referance to the image rect.
        self.rect = self.image.get_rect()

        # Set speed vector of player
        self.change_x = 0
        self.change_y = 0

        # List of sprites we can bump against
        self.level = None

        # Is the player attacking? (Alex)
        self.last_attack = 0

        # Set the attack range of the player (Alex)
        self.attack_rect = pygame.Rect((self.rect.x - 50, self.rect.y - 50), (self.rect.width + 100, self.rect.height + 100))
      

    def update(self):
        """ Move the player. """
        # Gravity
        self.calc_grav()

        #If the player is doing nothing
        
          
        # Move left/right
        if self.rect.x > 0:
            self.rect.x += self.change_x
            
        if self.rect.x < 0:
            self.rect.x += self.change_x
          
        # See if we hit anything
        block_hit_list = pygame.sprite.spritecollide(self, self.level.platform_list, False)
        for block in block_hit_list:
            # If we are moving right,
            # set our right side to the left side of the item we hit
            if self.change_x > 0:
                self.rect.right = block.rect.left
            elif self.change_x < 0:
                # Otherwise if we are moving left, do the opposite.
                self.rect.left = block.rect.right

        # Move up/down
        self.rect.y += self.change_y

        # Check and see if we hit anything
        block_hit_list = pygame.sprite.spritecollide(self, self.level.platform_list, False)
        for block in block_hit_list:

            # Reset our position based on the top/bottom of the object.
            if self.change_y > 0:
                self.rect.bottom = block.rect.top
            elif self.change_y < 0:
                self.rect.top = block.rect.bottom

            # Stop our vertical movement
            self.change_y = 0

        # Animations (code by Alex)
        if (self.last_attack > pygame.time.get_ticks() - 450):
          if self.last_attack > pygame.time.get_ticks() - 150:
            self.image = sprite_attack[0]
          elif self.last_attack > pygame.time.get_ticks() - 300:
            self.image = sprite_attack[1]
          else:
            self.image = sprite_attack[2]
        
      
        elif (self.change_y != 0):
          self.image = sprite_jump[1] if self.change_x > 0 else pygame.transform.flip(sprite_jump[1], True, False)
        elif (self.change_x != 0):
          if ((pygame.time.get_ticks() / (250 / 1)) % 3 >= 2):
            self.image = sprite_movement[2] if self.change_x > 0 else pygame.transform.flip(sprite_movement[2], True, False)
          elif ((pygame.time.get_ticks() / (250 / 1)) % 3 >= 1):
            self.image = sprite_movement[1] if self.change_x > 0 else pygame.transform.flip(sprite_movement[1], True, False)
          else:    
            self.image = sprite_movement[0] if self.change_x > 0 else pygame.transform.flip(sprite_movement[0], True, False)
        else:
          self.image = sprite_stationary[0]

        self.attack_rect = pygame.Rect((self.rect.x - 50, self.rect.y - 50), (self.rect.width + 100, self.rect.height + 100))

    
    def calc_grav(self):
        """ Calculate effect of gravity. """
        if self.change_y == 0:
            self.change_y = 1
        else:
            self.change_y += .45

        # See if we are on the ground.
        if self.rect.y >= dimensions.SCREEN_HEIGHT - self.rect.height and self.change_y >= 0:
            self.change_y = 0
            self.rect.y = dimensions.SCREEN_HEIGHT - self.rect.height


    def jump(self):
        """ Called when user hits 'jump' button. """
        # jump sound effect
        jump_sound.play()
        # move down a bit and see if there is a platform below us.
        # Move down 2 pixels because it doesn't work well if we only move down 1
        # when working with a platform moving down.
        self.rect.y += 2
        platform_hit_list = pygame.sprite.spritecollide(self, self.level.platform_list, False)
        self.rect.y -= 2

        # If it is ok to jump, set our speed upwards
        if len(platform_hit_list) > 0 or self.rect.bottom >= dimensions.SCREEN_HEIGHT:
            self.change_y = -17

    # Player-controlled movement:
    def go_left(self):
      # Called when the user hits the left arrow.
      if not self.last_attack > pygame.time.get_ticks() - 450:
        self.change_x = -4

    def go_right(self):
      # Called when the user hits the right arrow.
      if not self.last_attack > pygame.time.get_ticks() - 450:
        self.change_x = 4

    # Alex
    def attack(self, enemy_list):
        # plays kill sound
        kill_sound.play()
        self.change_x = 0
        self.last_attack = pygame.time.get_ticks()
        for enemy in enemy_list:
          if player.attack_rect.colliderect(enemy.rect):
            enemy.kill()
            enemy_library.score += 1
            print(enemy_library.score)
  
    def stop(self):
        """ Called when the user lets off the keyboard. """
        self.change_x = 0


# class by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Platform(pygame.sprite.Sprite):
    """ Platform the user can jump on """

    def __init__(self, width, height):
        """ Platform constructor. Assumes constructed with user passing in
            an array of 5 numbers like what's defined at the top of this code.
            """
        super().__init__()

        self.image = pygame.Surface([width, height])
        self.image.fill(colours.GREY)

        self.rect = self.image.get_rect()

# class by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level():
    """ This is a generic super-class used to define a level,"""

    # Lists of sprites used in all levels. Add or remove
    # lists as needed for your game. """
    platform_list = None
    enemy_list = None

    # Background image
    background = None

    # How far this world has been scrolled left/right
    world_shift = 0
    level_limit = -1000

    def __init__(self, player):
        """ Constructor. Pass in a handle to player. Needed for when moving platforms
            collide with the player. """
        self.platform_list = pygame.sprite.Group()
        self.enemy_list = pygame.sprite.Group()
        self.player = player

    # Update everythign on this level
    def update(self):
        """ Update everything in this level."""
        self.platform_list.update()
        self.enemy_list.update()

    def draw(self, screen):
        """ Draw everything on this level. """

        # Draw the background
        # We don't shift the background as much as the sprites are shifted
        # to give a feeling of depth.
        screen.fill(colours.GREY)
        screen.blit(self.background,(self.world_shift // 3,0))

        # Draw all the sprite lists that we have
        self.platform_list.draw(screen)
        self.enemy_list.draw(screen)

    def shift_world(self, shift_x):
        """ When the user moves left/right and we need to scroll everything: """

        # Keep track of the shift amount
        self.world_shift += shift_x

        # Go through all the sprite lists and shift
        for platform in self.platform_list:
            platform.rect.x += shift_x

        for enemy in self.enemy_list:
            enemy.rect.x += shift_x
            
# sub class by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_01(Level):
    """ Definition for level 1. """


    def __init__(self, player):
        """ Create level 1. """
        # set background
        self.background = pygame.image.load("1.png").convert()


        # Call the parent constructor
        Level.__init__(self, player)
        # level limit
        self.level_limit = -1100
        # list for random numbers
        self.plat = []

        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]

        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)


# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_02(Level):
    """ Definition for level 2. """

    def __init__(self, player):
        """ Create level 2. """

        # set background
        self.background = pygame.image.load("2.png").convert()

        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        self.plat = []
       # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]

 
        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)

# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_03(Level):
    """ Definition for level 3. """

    def __init__(self, player):
        """ Create level 3. """
        # set background
        self.background = pygame.image.load("3.png").convert()

        
        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        self.plat = []
        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]

        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)

# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_04(Level):
    """ Definition for level 4. """

    def __init__(self, player):
        """ Create level 4. """
        # set background
        self.background = pygame.image.load("4.png").convert()


        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        # list for random numbers
        self.plat = []

        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]

        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)

# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_05(Level):
    """ Definition for level 5. """

    def __init__(self, player):
        """ Create level 5. """
        # set background
        self.background = pygame.image.load("5.png").convert()

        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        # list for random numbers
        self.plat = []

        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]
        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)
            

# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_06(Level):
    """ Definition for level 6. """

    def __init__(self, player):
        """ Create level 6. """

        # set background
        self.background = pygame.image.load("6.png").convert()

        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        # list for random numbers
        self.plat = []

        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]
        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)

# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_07(Level):
    """ Definition for level 7. """

    def __init__(self, player):
        """ Create level 7. """
        # set background
        self.background = pygame.image.load("7.png").convert()

        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        # list for random numbers
        self.plat = []

        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]
        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)


# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_08(Level):
    """ Definition for level 8. """

    def __init__(self, player):
        """ Create level 8. """
        # set background
        self.background = pygame.image.load("8.png").convert()

        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        # list for random numbers
        self.plat = []

        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]
        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)



# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_09(Level):
    """ Definition for level 9. """

    def __init__(self, player):
        """ Create level 9. """
        # set background
        self.background = pygame.image.load("9.png").convert()

        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1100
        # list for random numbers
        self.plat = []

        # generate random numbers for the platforms
        for i in range(20):
            self.x = random.randrange(500, 1600, 110)
            self.y = random.randrange(149, 551, 150)
            self.plat.append(self.x)
            self.plat.append(self.y)

        # Array with width, height, x, and y of platform
        level = [
                 [210, 30, self.plat[0], self.plat[1]],
                 [210, 30, self.plat[2], self.plat[3]],
                 [210, 30, self.plat[4], self.plat[5]],
                 [210, 30, self.plat[6], self.plat[7]],
                 [210, 30, self.plat[8], self.plat[9]],
                 [210, 30, self.plat[10], self.plat[11]],
                 [210, 30, self.plat[12], self.plat[13]],
                 [210, 30, self.plat[14], self.plat[15]],
                 [210, 30, self.plat[16], self.plat[17]],
                 [210, 30, self.plat[18], self.plat[19]],
                 [210, 30, self.plat[20], self.plat[21]],
                 [210, 30, self.plat[22], self.plat[23]],
                 [210, 30, self.plat[24], self.plat[25]],
                 [210, 30, self.plat[26], self.plat[27]],
                 [210, 30, self.plat[28], self.plat[30]],
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]]
        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)


# subclass by Raein, base code before edits gotten from Programming Arcade examples
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13
class Level_10(Level):
    """ Definition for level 10. """

    def __init__(self, player):
        """ Create level 10. """
        # set background
        self.background = pygame.image.load("10.png").convert()
        # Call the parent constructor
        Level.__init__(self, player)
        self.level_limit = -1440


        # Array with width, height, x, and y of platform
        level = [
                 [300, 600, -300, 0],
                 [2000, 500, 0, -500]
        ]
        # Go through the array above and add platforms
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)

# Create the player
player = Player()
if enemy_library.health <= 0:
  loss() 
elif enemy_library.health >1:
  def main():
# Main Program by Raein, base code before edits gotten from Programming Arcade examples, any contributers list their name for their part 
# link: http://programarcadegames.com/index.php?chapter=introduction_to_sprites&lang=en#section_13

    # Create all the levels
    level_list = []
    level_list.append(Level_01(player))
    level_list.append(Level_02(player))
    level_list.append(Level_03(player))
    level_list.append(Level_04(player))
    level_list.append(Level_05(player))
    level_list.append(Level_06(player))
    level_list.append(Level_07(player))
    level_list.append(Level_08(player))
    level_list.append(Level_09(player))
    level_list.append(Level_10(player))

    # Set the current level
    current_level_no = 0
    current_level = level_list[current_level_no]

    active_sprite_list = pygame.sprite.Group()
    player.level = current_level

    player.rect.x = 340
    player.rect.y = dimensions.SCREEN_HEIGHT - player.rect.height
    active_sprite_list.add(player)

    # Loop until the user clicks the close button.
    done = False

    # Used to manage how fast the screen updates
    clock = pygame.time.Clock()

    enemy_list = pygame.sprite.Group()


    # This represents a block
    enemy = Enemy("ENstationary.png")

    # Set a random location for the block
 
    last_spawn = -10000;
    # -------- Main Program Loop -----------
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True   
          
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player.go_left()
                if event.key == pygame.K_RIGHT:
                    player.go_right()
                if event.key == pygame.K_UP:
                    player.jump()
                if event.key == pygame.K_SPACE:
                  player.attack(enemy_list)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT and player.change_x < 0:
                    player.stop()
                if event.key == pygame.K_RIGHT and player.change_x > 0:
                    player.stop()

        #This section done by Kohl is the code that prints a new enemy each time the level resets / the player goes to the new level.
        if current_level_no == 0 and enemy_library.enemy_number == 0:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1
        if current_level_no == 1 and enemy_library.enemy_number == 1:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1
        if current_level_no == 2 and enemy_library.enemy_number == 2:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1
        if current_level_no == 3 and enemy_library.enemy_number == 3:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1
        if current_level_no == 4 and enemy_library.enemy_number == 4:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1
        if current_level_no == 5 and enemy_library.enemy_number == 5:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1
        if current_level_no == 6 and enemy_library.enemy_number == 6:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1
        if current_level_no == 7 and enemy_library.enemy_number == 7:
             enemy.rect.x = 400
             enemy.rect.y = 200
             enemy_list.add(enemy)
             active_sprite_list.add(enemy)
             enemy_library.enemy_number += 1

          
        #The Collision detection for the enemies, (Alex)
        if (last_spawn < pygame.time.get_ticks() - 10000):
            last_spawn = pygame.time.get_ticks();
            enemy.rect.x = -50
            enemy.rect.y = -50
            enemy_list.add(enemy)
            active_sprite_list.add(enemy)
            enemy_library.enemy_number += 1      
  
        enemy_hit_list = pygame.sprite.spritecollide(player, enemy_list, True)

        #Let the player Die
        for enemy in enemy_hit_list:
            loss()
          
        # Update the player.
        active_sprite_list.update()

        # Update items in the level
        current_level.update()
        # If the player gets near the right side, shift the world left (-x)
        if player.rect.right >= 500:
            diff = player.rect.right - 500
            player.rect.right = 500
            current_level.shift_world(-diff)


        # If the player gets near the left side, shift the world right (+x)
        if player.rect.left <= 120:
            diff = 120 - player.rect.left
            player.rect.left = 120
            current_level.shift_world(diff)


        # If the player gets to the end of the level, go to the next level
        current_position = player.rect.x + current_level.world_shift
        if current_position < current_level.level_limit:
            player.rect.x = 120
            if current_level_no < len(level_list) - 1:
                current_level_no += 1
                current_level = level_list[current_level_no]
                player.level = current_level

        current_level.draw(screen)
        active_sprite_list.draw(screen)

        # ending message by Raein
        if current_level_no == 9:
            # plays sound
            victory.play()
            # font, size of text
            font2 = pygame.font.SysFont('Calibri', 20, True, False)
            # get the text 
            ending1 = font2.render(
                "You have completed CHARIOT, "
                "it is now your turn",
                True, colours.WHITE)
            ending2 = font2.render("to get the gold and go in the sunset. Well done!", True, colours.WHITE)
            # bilt on screen 
            screen.blit(ending1, [30, 300])
            screen.blit(ending2, [30, 335])


        # level counter by Raein
        # set font and size
        font = pygame.font.SysFont('Calibri', 20, True, False)
        # text
        level = font.render("Level: " + str(current_level_no+1), True, colours.BLACK)
        # bilt on screen 
        screen.blit(level, [30, 30])
        # text
        print_score = font.render("Score: " + str(enemy_library.score), True, colours.BLACK)
        # bilt on screen 
        screen.blit(print_score, [30, 50])

        # Limit to 60 frames per second
        clock.tick(60)

        # Go ahead and update the screen with what we've drawn.
        pygame.display.flip()

    # close the programing
    pygame.quit()

#call the main menu function
if __name__ == "__main__":
    main_menu()