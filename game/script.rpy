# ============================================================
# script.rpy - LÓGICA PRINCIPAL DEL JUEGO
# "El Castillo Olvidado" - Una aventura de misterio
# ============================================================
# Este archivo contiene toda la historia, los personajes,
# los escenarios, las decisiones y los finales.
# Los comentarios en español explican cada parte.
# ============================================================

# ============================================================
# PERSONAJES
# ============================================================
# Cada personaje tiene un nombre y un color de texto distinto.
# Formato: define nombre = Character("Nombre visible", color="#hex")
#   e = Ella (protagonista) - blanco
#   n = Narrador (voz del juego) - púrpura
#   s = Espectro (misterioso) - cian verdoso

define e = Character("Ella", color="#ffffff")
define n = Character("Narrador", color="#b066ff")
define s = Character("Espectro", color="#66ffcc")

# ============================================================
# FONDOS (Backgrounds)
# ============================================================
# Como no tenemos imágenes reales, usamos colores sólidos.
# Para usar imágenes reales:
#   1. Coloca archivos .jpg o .png en la carpeta game/
#   2. Cambia Solid("#color") por "nombre_archivo"
#   3. Ejemplo: image bg biblioteca = "biblioteca.jpg"
#
# Habitaciones del juego:
#   bg celda       = la celda donde despiertas
#   bg biblioteca  = biblioteca oscura con libros
#   bg torre       = torre con ventana al cielo
#   bg jardin      = jardín nocturno
#
# Fondos para los finales:
#   bg final_escape   = amanecer (final escapatoria)
#   bg final_misterio = púrpura místico (final conocimiento)
#   bg final_oscuro   = rojo oscuro (final oscuro)

image bg celda = Solid("#0d001a")
image bg biblioteca = Solid("#1a0033")
image bg torre = Solid("#0a0a2e")
image bg jardin = Solid("#001a0e")
image bg final_escape = Solid("#002244")
image bg final_misterio = Solid("#2a0044")
image bg final_oscuro = Solid("#220000")
image bg titulo = Solid("#0d001a")

# ============================================================
# MÚSICA Y SONIDO (Placeholders)
# ============================================================
# Instrucciones para añadir música:
#   1. Crea la carpeta: game/audio/
#   2. Coloca archivos de audio .ogg o .mp3
#   3. Descomenta las líneas que necesites
#   4. Úsalos con:  play music misterio
#                    play music tension fadein 1.0
#                    stop music fadeout 2.0
#
# Ejemplos:
# define audio.misterio = "audio/misterio.ogg"
# define audio.tension  = "audio/tension.ogg"
# define audio.triste   = "audio/triste.ogg"
# define audio.escape   = "audio/escape.ogg"
# define audio.puerta   = "audio/puerta.ogg"
#
# Para sonidos cortos (SFX):
# play sound puerta
# ============================================================

# ============================================================
# VARIABLES DE ESTADO DEL JUEGO
# ============================================================
# Estas variables guardan el progreso del jugador:
#   inventario_llave  = True si el jugador encontró la llave
#   libro_prohibido   = True si leyó el libro en la biblioteca
#   visto_atardecer   = True si miró por la ventana en la torre
#   visito_biblioteca = True si ya fue a la biblioteca
#   visito_torre      = True si ya fue a la torre
#   visito_jardin     = True si ya fue al jardín

default inventario_llave = False
default libro_prohibido = False
default visto_atardecer = False
default visito_biblioteca = False
default visito_torre = False
default visito_jardin = False

# ============================================================
# PANTALLA DE INVENTARIO (GUI)
# ============================================================
# Muestra los objetos que el jugador ha recogido.
# Se ve en la esquina superior derecha durante todo el juego.

screen inventario():
    if inventario_llave:
        frame:
            background Solid("#2a004488")
            xalign 1.0 yalign 0.0
            xmargin 10 ymargin 10
            padding (10, 5)
            vbox:
                text "Inventario" size 18 color="#b066ff"
                text "Llave Antigua" size 16 color="#ffd700"

# ============================================================
# INICIO DEL JUEGO
# ============================================================
# label start es el punto de entrada obligatorio en Ren'Py

label start:
    # Mostramos la pantalla de inventario en todo momento
    show screen inventario

    # Escena inicial: despertar en la celda
    scene bg celda with dissolve
    # play music misterio fadein 2.0  # Descomentar cuando tengas música

    n "Abres los ojos lentamente..."
    n "El frío de la piedra se filtra a través de tus ropas."
    n "El aire huele a humedad y misterio."
    e "¿Dónde... dónde estoy?"
    n "No recuerdas cómo llegaste aquí. Solo sabes que debes salir."
    n "Una tenue luz se cuela por la rendija de una puerta de madera."
    n "En la pared, alguien grabó unas palabras:"
    n "\"Tres caminos, un destino... elige con sabiduría.\""
    n "La puerta de la celda se abre con un chirrido. Tienes tres habitaciones para explorar."

    # Primera elección de habitación
    jump elegir_habitacion

# ============================================================
# ELECCIÓN DE HABITACIÓN
# ============================================================
# El jugador elige qué habitación visitar.
# Las opciones se deshabilitan una vez visitadas (condición "if not").

label elegir_habitacion:
    n "¿Qué habitación explorarás primero?"

    menu:
        "📚 Biblioteca - Los libros guardan secretos" if not visito_biblioteca:
            $ visito_biblioteca = True
            scene bg biblioteca with fade
            jump biblioteca

        "🏰 Torre - La vista desde lo alto" if not visito_torre:
            $ visito_torre = True
            scene bg torre with fade
            jump torre

        "🌿 Jardín - La noche en sus flores" if not visito_jardin:
            $ visito_jardin = True
            scene bg jardin with fade
            jump jardin

# ============================================================
# BIBLIOTECA
# ============================================================
# Una sala llena de estantes con libros antiguos.
# El jugador puede leer un libro prohibido o buscar objetos.

label biblioteca:
    n "La biblioteca es enorme. Estantes cubiertos de polvo se extienden hasta donde alcanza la vista."
    n "Un viejo candelabro ilumina débilmente la sala, creando sombras danzantes en las paredes."
    n "El olor a papel añejo y pergamino llena el ambiente."

    menu:
        "📖 Leer el libro antiguo encuadernado en cuero negro":
            $ libro_prohibido = True
            n "Tomas el libro con cuidado. La cubierta está grabada con símbolos que no reconoces."
            n "Al abrirlo, una energía antigua te envuelve. Las palabras brillan en la penumbra."
            e "N-no puedo dejar de leer... este conocimiento... es increíble."
            n "El libro habla de almas atrapadas, de un puente entre mundos, de un guardián eterno."
            n "Sientes que algo ha cambiado en ti. Ahora comprendes la verdadera naturaleza del castillo."

        "🔍 Buscar entre los estantes polvorientos":
            if inventario_llave:
                n "Revisas los estantes, pero ya no hay nada nuevo que encontrar. Solo polvo y más polvo."
            else:
                $ inventario_llave = True
                n "Entre libros olvidados, tus dedos tropiezan con algo frío y metálico."
                n "Escondida detrás de un grimorio, encuentras una llave antigua."
                e "¡Una llave! Está oxidada, pero parece que aún funciona."
                n "Te la guardas en el bolsillo. Nunca se sabe cuándo puede ser útil."

    jump despues_habitacion

# ============================================================
# TORRE
# ============================================================
# Una torre alta con una ventana que muestra la luna.
# El jugador puede mirar el paisaje o revisar un cofre.

label torre:
    n "Subes los escalones de piedra en espiral. La torre se eleva hacia el cielo nocturno."
    n "Una gran ventana en lo alto muestra la luna llena iluminando el paisaje."
    n "El viento entra por la abertura, trayendo el aroma de la noche."

    menu:
        "🌙 Mirar por la ventana hacia el jardín":
            $ visto_atardecer = True
            n "Te asomas a la ventana. El jardín se extiende abajo, bañado por la luz plateada de la luna."
            n "A lo lejos, ves un camino que serpentea hacia el bosque. Tal vez sea la salida..."
            n "El viento nocturno trae un susurro que parece decir tu nombre."
            e "Es hermoso... y a la vez, inquietante."

        "📦 Examinar el cofre de madera tallada":
            if inventario_llave:
                n "El cofre está vacío. Solo quedan telarañas y polvo en su interior."
            else:
                $ inventario_llave = True
                n "En la esquina, un cofre de madera tallada con símbolos llama tu atención."
                n "La cerradura está vieja y oxidada. Con un poco de esfuerzo, logras abrirla."
                n "Dentro, sobre un cojín de terciopelo raído, descansa una llave de hierro forjado."
                e "Debe abrir alguna puerta importante. Me la llevo."

    jump despues_habitacion

# ============================================================
# JARDÍN
# ============================================================
# Un jardín nocturno con flores brillantes y una fuente.
# El jugador puede seguir un sendero o examinar la fuente.

label jardin:
    n "El jardín nocturno es hermoso y misterioso. Flores que brillan con luz propia bordean los senderos."
    n "Una fuente de piedra en el centro refleja la luz de la luna, creando destellos plateados en el agua."
    n "El sonido del agua y los grillos crean una melodía nocturna."

    menu:
        "🚶 Seguir el sendero de piedra hacia la puerta de hierro":
            n "Caminas por el sendero que se adentra entre arbustos oscuros y flores luminiscentes."
            n "El sendero termina en una imponente puerta de hierro forjado, cerrada con un candado."
            if inventario_llave:
                n "Podrías abrirla con la llave que encontraste, pero... ¿estás listo para irte?"
                n "Decides esperar. Aún hay más que explorar en el castillo."
            else:
                n "Necesitarías una llave para abrir este candado. Tal vez haya una en alguna parte del castillo."

        "💧 Examinar la fuente en el centro":
            if inventario_llave:
                n "La fuente sigue murmurando su canción nocturna. El agua brilla con reflejos plateados bajo la luna."
                n "No hay nada nuevo aquí. Las aguas guardan silencio."
            else:
                $ inventario_llave = True
                n "Te acercas a la fuente. El agua es cristalina y refleja el cielo estrellado."
                n "Algo brilla en el fondo, entre los guijarros. ¡Es una llave!"
                n "Metes la mano en el agua fría y la recuperas."
                e "Debe haber caído aquí hace mucho tiempo. Hoy es mi día de suerte."

    jump despues_habitacion

# ============================================================
# DESPUÉS DE CADA HABITACIÓN
# ============================================================
# Verifica si el jugador ha visitado todas las habitaciones.
# Si falta alguna, pregunta cuál explorar a continuación.
# Si solo queda una, va automáticamente.

label despues_habitacion:
    # ¿Ya visitó las 3 habitaciones?
    if visito_biblioteca and visito_torre and visito_jardin:
        jump encuentro_espectro

    # Contamos cuántas faltan
    $ restantes = 0
    if not visito_biblioteca:
        $ restantes += 1
    if not visito_torre:
        $ restantes += 1
    if not visito_jardin:
        $ restantes += 1

    # Si solo queda una, vamos sin preguntar
    if restantes == 1:
        n "Solo queda una habitación por explorar..."
        if not visito_biblioteca:
            $ visito_biblioteca = True
            scene bg biblioteca with fade
            jump biblioteca
        if not visito_torre:
            $ visito_torre = True
            scene bg torre with fade
            jump torre
        $ visito_jardin = True
        scene bg jardin with fade
        jump jardin

    # Si quedan 2, preguntamos cuál visitar ahora
    n "Aún hay más lugares por explorar..."

    menu:
        "📚 Ir a la Biblioteca" if not visito_biblioteca:
            $ visito_biblioteca = True
            scene bg biblioteca with fade
            jump biblioteca

        "🏰 Ir a la Torre" if not visito_torre:
            $ visito_torre = True
            scene bg torre with fade
            jump torre

        "🌿 Ir al Jardín" if not visito_jardin:
            $ visito_jardin = True
            scene bg jardin with fade
            jump jardin

# ============================================================
# ENCUENTRO CON EL ESPECTRO
# ============================================================
# Después de explorar todo, el espectro del castillo aparece
# y el jugador debe tomar su decisión final.

label encuentro_espectro:
    scene bg celda with fade
    # stop music fadeout 2.0  # Descomentar cuando tengas música

    n "De repente, la temperatura baja varios grados. Una figura translúcida aparece frente a ti."
    n "Su forma es etérea, como un eco del pasado. Flota sobre el suelo de piedra."

    s "Has explorado cada rincón de mi castillo, mortal."
    s "Pocos se atreven a llegar tan lejos. La mayoría huye al despertar en la celda."
    e "¿Tu castillo? ¿Quién eres?"
    s "Fui el dueño de estas tierras... hace siglos. Ahora soy su guardián eterno."
    s "Has demostrado valor al llegar hasta aquí. Es hora de decidir tu destino."

    # Menú final con opciones condicionales según lo que encontró el jugador
    # Cada opción solo aparece si se cumplen las condiciones

    menu:
        "🔑 Usar la llave para abrir la puerta y escapar" if inventario_llave:
            jump final_escape

        "📖 Aceptar el conocimiento del libro y quedarse" if libro_prohibido:
            jump final_misterio

        "💫 Quedarse en el castillo para siempre":
            jump final_oscuro

# ============================================================
# FINAL 1: ESCAPE (EL AMANECER)
# ============================================================
# El jugador usó la llave para abrir la puerta principal
# y escapar del castillo al amanecer.

label final_escape:
    scene bg final_escape with fade
    # play music escape fadein 2.0  # Descomentar cuando tengas música

    n "Caminas hacia la gran puerta de la entrada principal, la llave firme en tu mano."
    n "La llave encaja perfectamente en la cerradura oxidada."
    n "Con un giro, la puerta se abre lentamente..."

    # play sound puerta  # Descomentar cuando tengas el sonido

    n "Afuera, el amanecer tiñe el cielo de tonos dorados, rosados y naranjas."
    n "El viento fresco del bosque acaricia tu rostro. Huele a libertad."

    e "¡Por fin! ¡Soy libre!"

    s "Ve, mortal. Has ganado tu libertad."
    s "Pero recuerda: el Castillo Olvidado siempre estará aquí, esperando tu regreso."

    n "Te alejas sin mirar atrás. El camino se extiende ante ti, lleno de posibilidades."
    n "Has escapado del Castillo Olvidado."
    n "Has sobrevivido para contar la historia."

    jump fin

# ============================================================
# FINAL 2: CONOCIMIENTO (EL GUARDIÁN)
# ============================================================
# El jugador acepta el conocimiento del libro prohibido
# y se convierte en el nuevo guardián del castillo.

label final_misterio:
    scene bg final_misterio with fade
    # play music misterio fadein 2.0  # Descomentar cuando tengas música

    n "Cierras los ojos y permites que el conocimiento del libro fluya a través de ti."
    n "El poder antiguo corre por tus venas como fuego líquido."
    n "Sientes cómo las paredes del castillo te reconocen, cómo las sombras te saludan."

    e "Yo... entiendo ahora. Este lugar, las almas atrapadas, el puente entre mundos..."

    s "Sí. Has visto la verdad. El castillo no es solo piedra y sombra."
    s "Es un umbral. Y alguien debe custodiar ese umbral."

    n "El espectro sonríe por primera vez. Su forma se vuelve más definida."

    s "Te ofrezco el puesto. Conviértete en el nuevo guardián del Castillo Olvidado."
    s "Acepta, y yo seré libre al fin. Rechaza, y esperaré otros cien años."

    menu:
        "✨ Aceptar el destino":
            n "Asientes solemnemente. El castillo resuena a tu alrededor."
            n "Sientes cómo los siglos de conocimiento fluyen hacia ti."
            n "El espectro se desvanece con una sonrisa de paz, finalmente liberado después de siglos."
            s "Gracias... ahora puedo descansar..."
            n "Te has convertido en el nuevo Guardián del Castillo Olvidado."
            n "Quizás algún día llegue alguien digno de tomar tu lugar."

        "🚫 Rechazar el poder":
            n "Sacudes la cabeza firmemente. Este no es tu destino."
            s "Entonces... quédate aquí hasta que cambies de opinión."
            n "El espectro desaparece, y las sombras te envuelven lentamente."
            n "El castillo te reclama de todos modos."
            n "Quizás en unos siglos... aceptes tu destino."

    jump fin

# ============================================================
# FINAL 3: OSCURIDAD (LA ETERNIDAD)
# ============================================================
# El jugador elige quedarse en el castillo,
# convirtiéndose en una de las almas atrapadas.

label final_oscuro:
    scene bg final_oscuro with fade
    # play music triste fadein 2.0  # Descomentar cuando tengas música

    n "Das un paso adelante, aceptando tu destino en la penumbra."

    s "Has elegido quedarte. Una decisión... interesante."
    s "El castillo siempre necesita nuevas almas para alimentar sus muros de piedra."

    n "Sientes cómo las sombras comienzan a envolverte como un manto frío."
    n "La luz del mundo exterior se desvanece lentamente, como un sueño que se olvida."

    e "¿Qué... qué está pasando? Mi cuerpo..."

    s "Te conviertes en parte del castillo ahora. Como yo. Como todos los que vinieron antes."
    s "Bienvenido a la eternidad, viajero."

    n "Tu cuerpo se vuelve etéreo, tus recuerdos comienzan a difuminarse."
    n "Pronto, serás tú quien guíe a los próximos desdichados que despierten en la celda."
    n "Serás tú quien susurre desde las sombras, quien ofrezca elecciones imposibles."
    n "El Castillo Olvidado tiene un nuevo habitante."
    n "Y el ciclo continúa..."

    jump fin

# ============================================================
# FIN DEL JUEGO
# ============================================================
# Muestra el mensaje final y ofrece volver a jugar o salir.

label fin:
    # stop music fadeout 3.0  # Descomentar cuando tengas música

    n "{size=36}FIN{/size}"
    n "Gracias por jugar 'El Castillo Olvidado'"
    n "Una aventura creada con Ren'Py"

    # Menú post-créditos: reiniciar o volver al título
    menu:
        "🔄 Volver a jugar":
            # Reiniciamos todas las variables para empezar de cero
            $ inventario_llave = False
            $ libro_prohibido = False
            $ visto_atardecer = False
            $ visito_biblioteca = False
            $ visito_torre = False
            $ visito_jardin = False
            jump start

        "🏠 Menú principal":
            return
