import pygame
import random
import time
from game_utils import Card, NeonButton, get_font_grafiti_small, get_font_grafiti_medium, BLACK, WHITE, NEON_GREEN, NEON_BLUE, NEON_PINK, NEON_YELLOW, NEON_PURPLE, draw_decorative_background, calculate_card_positions, calculate_margin

def hard_level(screen, SCREEN_WIDTH, SCREEN_HEIGHT):
    # Configuración del nivel difícil
    rows, cols = 4, 7
    
    # USAR SISTEMA RESPONSIVE
    margin = calculate_margin(SCREEN_WIDTH)
    start_x, start_y, card_width, card_height = calculate_card_positions(SCREEN_WIDTH, SCREEN_HEIGHT, 120, 150, cols, rows, margin)
    
    #Botón a la derecha, contador a la izquierda
    button_x = SCREEN_WIDTH - 100  # Derecha
    button_y = 50  # Superior
    pairs_x = 30  # Izquierda
    pairs_y = 30  # Superior
    
    # Crear pares de cartas - 13 pares (26 cartas)
    values = list(range(1, 14))  # Valores 1 al 13 (13 pares)
    card_values = values + values  # Duplicar para los pares
    
    random.shuffle(card_values)
    
    # Crear cartas - usaremos 26 de las 28 posiciones posibles
    cards = []
    positions_used = 0
    for row in range(rows):
        for col in range(cols):
            # Solo crear 26 cartas, dejar 2 posiciones vacías
            if positions_used >= 26:
                break
                
            x = start_x + col * (card_width + margin)
            y = start_y + row * (card_height + margin)
            value = card_values[positions_used]
            cards.append(Card(x, y, card_width, card_height, value))
            positions_used += 1
    
    # Variables del juego
    flipped_cards = []
    matched_pairs = 0
    total_pairs = 13  # 13 pares a encontrar
    
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Verificar clic en cartas
                for card in cards:
                    if card.check_click(mouse_pos):
                        card.is_flipped = True
                        flipped_cards.append(card)
                        
                        # Verificar si hay dos cartas volteadas
                        if len(flipped_cards) == 2:
                            # Verificar si coinciden
                            if flipped_cards[0].value == flipped_cards[1].value:
                                flipped_cards[0].is_matched = True
                                flipped_cards[1].is_matched = True
                                matched_pairs += 1
                                flipped_cards = []
                                
                                # Verificar si se completó el nivel
                                if matched_pairs == total_pairs:
                                    show_victory_message(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
                                    return "level_selection"
                            else:
                                # Voltear las cartas después de un breve tiempo
                                pygame.display.flip()
                                time.sleep(1)
                                flipped_cards[0].is_flipped = False
                                flipped_cards[1].is_flipped = False
                                flipped_cards = []
                
                # Verificar clic en botón volver
                back_button = NeonButton(button_x, button_y, "Volver", NEON_PINK)
                if back_button.check_click(mouse_pos):
                    return "level_selection"
        
        # Dibujar fondo NEGRO
        screen.fill(BLACK)
        
        # Dibujar fondo decorativo con formas
        draw_decorative_background(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Dibujar cartas
        for card in cards:
            card.draw(screen)
        
        # Contador de pares
        pairs_text = get_font_grafiti_small().render(f"Pares: {matched_pairs}/{total_pairs}", True, NEON_GREEN)
        screen.blit(pairs_text, (pairs_x, pairs_y))
        
        # Botón volver
        back_button = NeonButton(button_x, button_y, "Volver", NEON_PINK)
        back_button.draw(screen, mouse_pos)
        
        pygame.display.flip()
    
    return "level_selection"

def show_victory_message(screen, SCREEN_WIDTH, SCREEN_HEIGHT):
    # Fondo semi-transparente
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 200))  # Negro semi-transparente
    screen.blit(overlay, (0, 0))
    
    # Caja de mensaje fosforescente
    message_box = pygame.Surface((600, 200))
    message_box.fill(BLACK)
    pygame.draw.rect(message_box, NEON_GREEN, message_box.get_rect(), 4)
    
    # Texto fosforescente
    font_large = get_font_grafiti_medium()
    font_small = get_font_grafiti_small()
    
    line1 = font_large.render("¡FELICIDADES!", True, NEON_PINK)
    line2 = font_small.render("¡ENCONTRASTE LOS PARES!", True, NEON_BLUE)
    
    message_box.blit(line1, (message_box.get_width()//2 - line1.get_width()//2, 50))
    message_box.blit(line2, (message_box.get_width()//2 - line2.get_width()//2, 120))
    
    screen.blit(message_box, (SCREEN_WIDTH//2 - 300, SCREEN_HEIGHT//2 - 100))
    pygame.display.flip()
    
    # Esperar 3 segundos
    start_time = time.time()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                waiting = False
        
        if time.time() - start_time > 3:
            waiting = False