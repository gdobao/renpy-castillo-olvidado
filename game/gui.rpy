## gui.rpy - Tema visual oscuro con colores púrpura/oscuros
## =======================================================
## Personaliza la apariencia del juego: colores, fuentes, botones, etc.
## Todo el tema está diseñado para dar un ambiente misterioso.

## ============================================================
## COLORES DEL TEMA
## ============================================================

define COLOR_FONDO = "#0d001a"      # Fondo principal (negro púrpura muy oscuro)
define COLOR_PRIMARY = "#b066ff"    # Púrpura principal (acento)
define COLOR_SECONDARY = "#330066"  # Púrpura más oscuro (hover)
define COLOR_TEXT = "#ffffff"       # Blanco para texto legible
define COLOR_BG_BOX = "#0d001ae6"  # Fondo semi-transparente para cuadros

## ============================================================
## VENTANA DE DIÁLOGO
## ============================================================
## Estilo de la ventana donde aparecen los textos del narrador/personajes

style window:
    background Solid(COLOR_BG_BOX)   # Fondo semi-transparente
    xpadding 40                       # Espaciado horizontal interno
    ypadding 20                       # Espaciado vertical interno
    xalign 0.5                        # Centrada horizontalmente
    yalign 1.0                        # Pegada a la parte inferior

## ============================================================
## TEXTO DE LOS PERSONAJES
## ============================================================

## Nombre del personaje (ej: "Ella", "Narrador", "Espectro")
style say_label:
    color COLOR_PRIMARY               # Color púrpura para el nombre
    size 28                           # Tamaño de fuente
    line_spacing 2

## Texto del diálogo (lo que dice el personaje)
style say_dialogue:
    color COLOR_TEXT                  # Blanco para el diálogo
    size 24                           # Tamaño de fuente
    line_spacing 4                    # Espacio entre líneas

## ============================================================
## BOTONES DE MENÚ (Decisiones del jugador)
## ============================================================
## Estos estilos controlan cómo se ven las opciones en los menús

## Botón (el contenedor)
style menu_choice_button:
    background Solid(COLOR_FONDO)     # Fondo oscuro
    hover_background Solid(COLOR_SECONDARY)  # Color al pasar el mouse
    padding (30, 15)                  # Espaciado interno
    xminimum 400                      # Ancho mínimo del botón

## Texto dentro del botón
style menu_choice:
    color COLOR_TEXT                  # Blanco normal
    hover_color COLOR_PRIMARY         # Púrpura al pasar el mouse
    size 22                           # Tamaño de fuente

## ============================================================
## TEXTO DE INTERFAZ (Botones generales, títulos, etc.)
## ============================================================

style button_text:
    color COLOR_TEXT
    hover_color COLOR_PRIMARY
    size 22

style gui_text:
    color COLOR_TEXT
    size 22

## ============================================================
## MENÚ PRINCIPAL (Title Screen)
## ============================================================
## Configuración del texto en la pantalla de título

style main_menu_text:
    color COLOR_PRIMARY               # Título en púrpura
    size 36                           # Más grande para el título

style main_menu_version:
    color COLOR_PRIMARY
    size 18

## ============================================================
## FRAME DE INVENTARIO
## ============================================================
## Estilo para el recuadro del inventario

style inventory_frame:
    background Solid("#2a004488")     # Fondo semi-transparente púrpura
    padding (10, 5)
