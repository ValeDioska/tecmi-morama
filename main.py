import pygame
import sys
from game_utils import init_fonts
from inicioPage import start_screen, level_selection_screen
from nivelFacil import easy_level
from nivelMedio import medium_level
from nivelDificil import hard_level

# Configuración de la pantalla
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

def main():
    # Inicializar Pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Tecmi Morama")
    
    # Inicializar fuentes
    init_fonts()
    
    # Estado inicial
    current_screen = "start"
    
    # Bucle principal del juego
    running = True
    while running:
        if current_screen == "start":
            result = start_screen(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
            current_screen = result
        
        elif current_screen == "level_selection":
            result = level_selection_screen(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
            current_screen = result
        
        elif current_screen == "easy":
            result = easy_level(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
            current_screen = result
        
        elif current_screen == "medium":
            result = medium_level(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
            current_screen = result
        
        elif current_screen == "hard":
            result = hard_level(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
            current_screen = result
        
        elif current_screen == "quit":
            running = False
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()