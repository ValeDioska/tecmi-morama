import pygame
import os
import math

# Paleta de colores fosforescentes sobre negro
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
NEON_PINK = (255, 20, 147)
NEON_GREEN = (57, 255, 20)
NEON_BLUE = (0, 191, 255)
NEON_YELLOW = (255, 255, 0)
NEON_PURPLE = (138, 43, 226)

# Fuentes
_font_grafiti_large = None
_font_grafiti_medium = None
_font_grafiti_small = None

# Imágenes
_card_back_image = None
_card_images = {}

# Mapeo de nombres de archivo a valores numéricos
CARD_NAME_MAPPING = {
    # Asigna cada nombre de archivo a un número
    'alex.png': 1,
    'alexPeluche.png': 2,
    'arteYcultura.png': 3,
    'atheltics.png': 4,
    'halconTecmi.png': 5,
    'logo arbol tecmi.png': 6,
    'myFudness.png': 7,
    'prepatecmi.png': 8,
    'sociedadAgua.png': 9,
    'sociedadAire.png': 10,
    'sociedadFuego.png': 11,
    'sociedasTierra.png': 12,
    'VivirAconciencia.png': 13
}

def init_fonts():
    global _font_grafiti_large, _font_grafiti_medium, _font_grafiti_small, _card_back_image, _card_images
    
    # Intentar cargar fuentes estilo graffiti/sprites
    available_fonts = ['comicsansms', 'arial', 'couriernew']
    font_name = None
    
    for font in available_fonts:
        if font in pygame.font.get_fonts():
            font_name = font
            break
    
    if font_name is None:
        font_name = None  # Usar fuente por defecto
    
    # Fuentes con estilo graffiti (bold e italic para efecto sprite)
    _font_grafiti_large = pygame.font.SysFont(font_name, 80, bold=True)
    _font_grafiti_medium = pygame.font.SysFont(font_name, 48, bold=True)
    _font_grafiti_small = pygame.font.SysFont(font_name, 32, bold=True)
    
    # Cargar imagen del reverso de la carta
    try:
        image_path = os.path.join('assets', 'images', 'BackCarta.png')
        _card_back_image = pygame.image.load(image_path)
        print("✅ Imagen de reverso de carta cargada correctamente")
    except Exception as e:
        print(f"❌ No se pudo cargar la imagen BackCarta.png: {e}")
        _card_back_image = None
    
    # Cargar imágenes de las cartas usando el mapeo
    try:
        cartas_folder = os.path.join('assets', 'cartas')
        if os.path.exists(cartas_folder):
            loaded_count = 0
            for filename in os.listdir(cartas_folder):
                if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                    # Usar el mapeo para obtener el valor
                    if filename in CARD_NAME_MAPPING:
                        card_value = CARD_NAME_MAPPING[filename]
                        image_path = os.path.join(cartas_folder, filename)
                        _card_images[card_value] = pygame.image.load(image_path)
                        print(f"✅ Cargada imagen {filename} como carta {card_value}")
                        loaded_count += 1
                    else:
                        print(f"⚠️ No hay mapeo para: {filename}")
            
            print(f"📊 Total de imágenes cargadas: {loaded_count}/{len(CARD_NAME_MAPPING)}")
            
            # Verificar si tenemos suficientes imágenes para los niveles
            if loaded_count < 5:
                print("❌ No hay suficientes imágenes para el nivel fácil (se necesitan 5)")
            if loaded_count < 9:
                print("⚠️ No hay suficientes imágenes para el nivel medio (se necesitan 9)")
            if loaded_count < 13:
                print("⚠️ No hay suficientes imágenes para el nivel difícil (se necesitan 13)")
                
        else:
            print("❌ No se encontró la carpeta assets/cartas")
    except Exception as e:
        print(f"❌ Error cargando imágenes de cartas: {e}")

def get_font_grafiti_large():
    return _font_grafiti_large

def get_font_grafiti_medium():
    return _font_grafiti_medium

def get_font_grafiti_small():
    return _font_grafiti_small

def get_card_back_image():
    return _card_back_image

def get_card_image(value):
    return _card_images.get(value)

def get_available_card_count():
    """Devuelve la cantidad de imágenes de cartas disponibles"""
    return len(_card_images)

class NeonButton:
    def __init__(self, x, y, text, neon_color):
        self.text = text
        self.neon_color = neon_color
        self.font = get_font_grafiti_medium()
        self.text_surface = self.font.render(text, True, neon_color)
        self.text_rect = self.text_surface.get_rect(center=(x, y))
        # Área clickeable más grande
        self.click_area = pygame.Rect(self.text_rect.x - 30, self.text_rect.y - 15, 
                                    self.text_rect.width + 60, self.text_rect.height + 30)
        
    def draw(self, surface, mouse_pos):
        # Efecto de brillo cuando hay hover
        if self.click_area.collidepoint(mouse_pos):
            # Dibujar efecto de glow
            glow_surface = self.font.render(self.text, True, WHITE)
            surface.blit(glow_surface, self.text_rect)
        else:
            surface.blit(self.text_surface, self.text_rect)
    
    def check_click(self, pos):
        return self.click_area.collidepoint(pos)

class Card:
    def __init__(self, x, y, width, height, value):
        self.rect = pygame.Rect(x, y, width, height)
        self.value = value
        self.is_flipped = False
        self.is_matched = False
        
        # Escalar la imagen del reverso al tamaño de la carta si existe
        if get_card_back_image():
            self.card_back = pygame.transform.scale(get_card_back_image(), (width, height))
        else:
            self.card_back = None
            
        # Escalar la imagen frontal si existe
        card_image = get_card_image(value)
        if card_image:
            # Escalar manteniendo la relación de aspecto
            image_ratio = card_image.get_width() / card_image.get_height()
            card_ratio = width / height
            
            if image_ratio > card_ratio:
                # La imagen es más ancha que la carta
                new_width = width - 10  # Margen interno
                new_height = int(new_width / image_ratio)
            else:
                # La imagen es más alta que la carta
                new_height = height - 10  # Margen interno
                new_width = int(new_height * image_ratio)
                
            self.card_front = pygame.transform.scale(card_image, (new_width, new_height))
        else:
            self.card_front = None
    
    def draw(self, surface):
        if self.is_matched:
            # Carta emparejada - verde fosforescente
            pygame.draw.rect(surface, NEON_GREEN, self.rect, border_radius=8)
            pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=8)
            
            if self.card_front:
                # Mostrar imagen centrada
                img_rect = self.card_front.get_rect(center=self.rect.center)
                surface.blit(self.card_front, img_rect)
            else:
                # Fallback: mostrar número
                text = get_font_grafiti_small().render(str(self.value), True, BLACK)
                text_rect = text.get_rect(center=self.rect.center)
                surface.blit(text, text_rect)
                
        elif self.is_flipped:
            # Carta volteada - azul fosforescente
            pygame.draw.rect(surface, NEON_BLUE, self.rect, border_radius=8)
            pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=8)
            
            if self.card_front:
                # Mostrar imagen centrada
                img_rect = self.card_front.get_rect(center=self.rect.center)
                surface.blit(self.card_front, img_rect)
            else:
                # Fallback: mostrar número
                text = get_font_grafiti_small().render(str(self.value), True, BLACK)
                text_rect = text.get_rect(center=self.rect.center)
                surface.blit(text, text_rect)
                
        else:
            # Carta boca abajo
            if self.card_back:
                # Usar la imagen del reverso
                surface.blit(self.card_back, self.rect)
                # Agregar borde blanco para mejor visibilidad
                pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=8)
            else:
                # Fallback: usar color fosforescente si no hay imagen
                pygame.draw.rect(surface, NEON_PINK, self.rect, border_radius=8)
                pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=8)
    
    def check_click(self, pos):
        return self.rect.collidepoint(pos) and not self.is_flipped and not self.is_matched

# Funciones para dibujar formas decorativas fosforescentes
def draw_neon_star(surface, x, y, size, color):
    """Dibuja una estrella fosforescente"""
    points = []
    for i in range(5):
        # Puntas exteriores
        angle = 2 * math.pi * i / 5 - math.pi / 2
        outer_x = x + size * 0.8 * math.cos(angle)
        outer_y = y + size * 0.8 * math.sin(angle)
        points.append((outer_x, outer_y))
        
        # Puntas interiores
        inner_angle = angle + math.pi / 5
        inner_x = x + size * 0.4 * math.cos(inner_angle)
        inner_y = y + size * 0.4 * math.sin(inner_angle)
        points.append((inner_x, inner_y))
    
    pygame.draw.polygon(surface, color, points, 2)

def draw_neon_heart(surface, x, y, size, color):
    """Dibuja un corazón fosforescente"""
    # Corazón simple usando dos círculos y un triángulo
    left_circle_center = (x - size//3, y - size//4)
    right_circle_center = (x + size//3, y - size//4)
    circle_radius = size//3
    
    # Dibujar círculos superiores
    pygame.draw.circle(surface, color, left_circle_center, circle_radius, 2)
    pygame.draw.circle(surface, color, right_circle_center, circle_radius, 2)
    
    # Dibujar triángulo inferior
    points = [(x, y + size//2), (x - size, y - size//3), (x + size, y - size//3)]
    pygame.draw.polygon(surface, color, points, 2)

def draw_neon_lightning(surface, x, y, size, color):
    """Dibuja un rayo fosforescente"""
    points = [
        (x, y - size),
        (x + size//2, y - size//3),
        (x, y),
        (x + size//2, y + size//3),
        (x - size//3, y + size//4),
        (x + size//4, y + size),
        (x - size//2, y + size//2),
        (x, y)
    ]
    pygame.draw.lines(surface, color, False, points, 2)

def draw_neon_wave(surface, x, y, width, height, color):
    """Dibuja una onda fosforescente"""
    points = []
    for i in range(width):
        wave_x = x + i
        wave_y = y + height * 0.5 + height * 0.3 * math.sin(i * 0.1)
        points.append((wave_x, wave_y))
    
    if len(points) > 1:
        pygame.draw.lines(surface, color, False, points, 2)

def draw_decorative_background(surface, SCREEN_WIDTH, SCREEN_HEIGHT):
    """Dibuja un fondo decorativo con formas fosforescentes"""
    # Estrellas en diferentes posiciones y colores
    draw_neon_star(surface, 100, 100, 20, NEON_PINK)
    draw_neon_star(surface, SCREEN_WIDTH - 150, 80, 15, NEON_BLUE)
    draw_neon_star(surface, 200, SCREEN_HEIGHT - 120, 25, NEON_YELLOW)
    draw_neon_star(surface, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 200, 18, NEON_GREEN)
    
    # Corazones
    draw_neon_heart(surface, 80, SCREEN_HEIGHT - 80, 30, NEON_PINK)
    draw_neon_heart(surface, SCREEN_WIDTH - 80, 300, 25, NEON_PURPLE)
    
    # Rayos
    draw_neon_lightning(surface, SCREEN_WIDTH - 200, 150, 40, NEON_YELLOW)
    draw_neon_lightning(surface, 150, 400, 35, NEON_BLUE)
    
    # Ondas
    draw_neon_wave(surface, 50, 200, 100, 20, NEON_GREEN)
    draw_neon_wave(surface, SCREEN_WIDTH - 150, SCREEN_HEIGHT - 100, 100, 15, NEON_PURPLE)
    
    # Círculos decorativos
    pygame.draw.circle(surface, NEON_BLUE, (SCREEN_WIDTH - 250, 250), 25, 2)
    pygame.draw.circle(surface, NEON_GREEN, (300, SCREEN_HEIGHT - 150), 20, 2)
    pygame.draw.circle(surface, NEON_PINK, (SCREEN_WIDTH - 350, SCREEN_HEIGHT - 50), 30, 2)

# FUNCIONES RESPONSIVE MEJORADAS
def calculate_card_positions(SCREEN_WIDTH, SCREEN_HEIGHT, fixed_width, fixed_height, cols, rows, margin=10):
    """Calcula posiciones para cartas de tamaño fijo, ajustando si no caben"""
    
    # Calcular espacio total necesario con tamaño fijo
    total_width_needed = cols * fixed_width + (cols - 1) * margin
    total_height_needed = rows * fixed_height + (rows - 1) * margin
    
    # Espacio disponible (dejando margen para UI)
    available_width = SCREEN_WIDTH - 40
    available_height = SCREEN_HEIGHT - 120  # Más espacio para botones y título
    
    # Verificar si caben en pantalla
    if total_width_needed <= available_width and total_height_needed <= available_height:
        # Si caben, usar tamaño fijo y centrar
        start_x = (SCREEN_WIDTH - total_width_needed) // 2
        start_y = 100  # Más arriba para nivel difícil
        return start_x, start_y, fixed_width, fixed_height
    else:
        # Si no caben, calcular escala necesaria manteniendo relación de aspecto
        width_scale = available_width / total_width_needed
        height_scale = available_height / total_height_needed
        scale = min(width_scale, height_scale)  # Usar la escala más restrictiva
        
        # Calcular nuevo tamaño escalado
        scaled_width = int(fixed_width * scale)
        scaled_height = int(fixed_height * scale)
        
        # Asegurar tamaño mínimo
        min_size = 60
        scaled_width = max(scaled_width, min_size)
        scaled_height = max(scaled_height, int(min_size * (fixed_height / fixed_width)))
        
        # Recalcular posiciones con tamaño escalado
        total_width_scaled = cols * scaled_width + (cols - 1) * margin
        total_height_scaled = rows * scaled_height + (rows - 1) * margin
        
        start_x = (SCREEN_WIDTH - total_width_scaled) // 2
        start_y = 100
        
        return start_x, start_y, scaled_width, scaled_height

def calculate_margin(SCREEN_WIDTH):
    """Calcula margen responsive"""
    base_margin = 8  # Un poco menos para nivel difícil
    scale_factor = SCREEN_WIDTH / 800
    return max(int(base_margin * scale_factor), 4)

def get_safe_button_position(SCREEN_WIDTH, SCREEN_HEIGHT):
    """Calcula posición segura para botones que no interfiera con cartas"""
    return SCREEN_WIDTH - 100, 50  # Esquina superior derecha fija

# Funciones legacy para compatibilidad con otros niveles
def get_button_y_position(SCREEN_HEIGHT):
    """Función legacy para compatibilidad - usar get_safe_button_position en su lugar"""
    return SCREEN_HEIGHT - 80