import pygame
import sys
from game_utils import NeonButton, get_font_grafiti_large, get_font_grafiti_medium, BLACK, WHITE, NEON_PINK, NEON_GREEN, NEON_BLUE, NEON_YELLOW, NEON_PURPLE

def start_screen(screen, SCREEN_WIDTH, SCREEN_HEIGHT):
    # Fondo NEGRO como base
    background_color = BLACK
    
    # Título principal "TECMI-MORAMA" 
    title_text = get_font_grafiti_large().render("TECMI-MORAMA", True, NEON_PINK)
    title_rect = title_text.get_rect(center=(SCREEN_WIDTH//2, 150))
    
    # Subtítulo "Bienvenido"
    subtitle_text = get_font_grafiti_medium().render("Bienvenido", True, NEON_GREEN)
    subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH//2, 240))
    
    # Botón "Iniciar" 
    start_button = NeonButton(SCREEN_WIDTH//2, 350, "Iniciar", NEON_BLUE)
    
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.check_click(mouse_pos):
                    return "level_selection"
        
        # Dibujar fondo NEGRO
        screen.fill(background_color)
        
        # Dibujar elementos fosforescentes
        screen.blit(title_text, title_rect)
        screen.blit(subtitle_text, subtitle_rect)
        start_button.draw(screen, mouse_pos)
        
        # Efectos decorativos fosforescentes
        pygame.draw.circle(screen, NEON_YELLOW, (100, 100), 20, 2)
        pygame.draw.circle(screen, NEON_PINK, (SCREEN_WIDTH - 100, 100), 15, 2)
        pygame.draw.rect(screen, NEON_GREEN, (50, SCREEN_HEIGHT - 80, 60, 10), border_radius=5)
        pygame.draw.rect(screen, NEON_BLUE, (SCREEN_WIDTH - 110, SCREEN_HEIGHT - 80, 60, 10), border_radius=5)
        
        pygame.display.flip()
    
    return "quit"

def level_selection_screen(screen, SCREEN_WIDTH, SCREEN_HEIGHT):
    # Fondo NEGRO
    background_color = BLACK
    
    # Título "TecMi-Morama"
    title_text = get_font_grafiti_large().render("TecMi-Morama", True, NEON_PINK)
    title_rect = title_text.get_rect(center=(SCREEN_WIDTH//2, 80))
    
    # Botones de niveles con diferentes colores fosforescentes
    easy_button = NeonButton(SCREEN_WIDTH//2, 180, "Nivel Facil", NEON_GREEN)
    medium_button = NeonButton(SCREEN_WIDTH//2, 280, "Nivel Medio", NEON_YELLOW) 
    hard_button = NeonButton(SCREEN_WIDTH//2, 380, "Nivel Dificíl", NEON_PINK)
    
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy_button.check_click(mouse_pos):
                    return "easy"
                elif medium_button.check_click(mouse_pos):
                    return "medium"
                elif hard_button.check_click(mouse_pos):
                    return "hard"
        
        # Dibujar fondo NEGRO
        screen.fill(background_color)
        
        # Dibujar título
        screen.blit(title_text, title_rect)
        
        # Dibujar botones fosforescentes
        easy_button.draw(screen, mouse_pos)
        medium_button.draw(screen, mouse_pos)
        hard_button.draw(screen, mouse_pos)
        
        # Elementos decorativos fosforescentes
        pygame.draw.line(screen, NEON_BLUE, (50, 200), (200, 200), 3)
        pygame.draw.line(screen, NEON_GREEN, (SCREEN_WIDTH - 200, 300), (SCREEN_WIDTH - 50, 300), 3)
        pygame.draw.circle(screen, NEON_PURPLE, (SCREEN_WIDTH//2, 450), 30, 2)
        
        pygame.display.flip()
    
    return "back"