"""Guion del video "¿Cómo funciona una PS5?" — una frase por bloque (b0, b1, ...).

Las secciones (SECCION) marcan pausas más largas entre bloques temáticos.
"""

NARRACION = [
    # 0 calculadora
    "Esto es una calculadora.",                                                                   # b0
    "Aprietas un botón, y hace una cuenta.",                                                      # b1
    "Adentro tiene interruptores diminutos, que solo saben estar prendidos o apagados.",          # b2
    "Combinando miles de ellos, suma, resta y multiplica.",                                       # b3
    "Para que un juego se mueva, hacen falta diez billones de cuentas por segundo.",              # b4
    "Ninguna calculadora llega a eso.",                                                           # b5
    # 1 chip
    "Necesitas un chip con más de diez mil millones de interruptores.",                           # b6
    "Pero un solo cerebro no alcanza. Así que pones dos, en el mismo chip.",                      # b7
    "El primero es el que piensa. Tiene ocho núcleos, como ocho trabajadores.",                   # b8
    "Decide las reglas del juego: dónde está cada enemigo, cómo cae cada objeto, qué pasa cuando chocan.",  # b9
    "El segundo es el que dibuja.",                                                               # b10
    "Tiene más de dos mil calculadoras chiquitas, que trabajan todas al mismo tiempo.",           # b11
    "Arma el mundo con millones de triángulos, y después pinta cada punto de la pantalla.",       # b12
    "En una tele 4K son más de ocho millones de puntos, decenas de veces por segundo.",           # b13
    "El que piensa le pasa al que dibuja la lista de lo que tiene que dibujar.",                  # b14
    # 2 memoria
    "Problema: los dos son tan rápidos que no pueden esperar.",                                   # b15
    "Necesitan tener a mano todo lo que están usando.",                                           # b16
    "Así que rodeas al chip con memoria: ocho chips en círculo, conectados por caminos de cobre.",  # b17
    "Es una mesa de trabajo que comparten los dos cerebros.",                                     # b18
    "Por esos caminos pasan cuatrocientos cuarenta y ocho gigas por segundo.",                    # b19
    # 3 almacenamiento
    "Pero la mesa tiene dieciséis gigas, y un juego pesa muchísimo más.",                         # b20
    "El resto tiene que esperar guardado en algún lado.",                                         # b21
    "En la PS4, esperaba en un disco que giraba. Un brazo tenía que moverse hasta cada dato.",    # b22
    "Era lento. Por eso las pantallas de carga eran eternas.",                                    # b23
    "Así que sacas el disco, y sueldas memoria directo a la placa.",                              # b24
    "Sin partes que se muevan. Doce carriles leyendo al mismo tiempo.",                           # b25
    "Pero los datos vienen comprimidos, apretados para que ocupen menos.",                        # b26
    "Desarmarlos le costaría al chip nueve núcleos.",                                             # b27
    "Y el que piensa tiene ocho.",                                                                # b28
    "Así que le agregas una pieza que solo hace eso: descomprimir.",                              # b29
    "Ahora la mesa se llena entera en dos segundos.",                                             # b30
    "Tan rápido, que el juego carga lo que vas a ver justo antes de que lo veas.",                # b31
    # 4 energía
    "Todo esto necesita energía.",                                                                # b32
    "La electricidad del enchufe llega con demasiada fuerza para el chip.",                       # b33
    "Así que pones una fuente, que la convierte en la corriente que usa la consola.",             # b34
    "Pero el chip necesita todavía menos: alrededor de un voltio.",                               # b35
    "Al lado del chip pones reguladores que la vuelven a bajar, y capacitores que la mantienen estable.",  # b36
    "Si el voltaje tiembla un instante, el chip se equivoca en una cuenta.",                      # b37
    # 5 calor
    "Problema: toda esa electricidad termina convertida en calor.",                               # b38
    "Si el chip se calienta de más, tiene que frenarse.",                                         # b39
    "Le pones encima un bloque de metal con aletas, y tubos de cobre.",                           # b40
    "Adentro de cada tubo hay un poco de líquido.",                                               # b41
    "Del lado caliente, se evapora y sube. En las aletas, se enfría y vuelve.",                   # b42
    "Así el calor viaja lejos del chip, sin ningún motor.",                                       # b43
    "El bloque es tan grande que ocupa casi la mitad de la consola.",                             # b44
    "Pero entre el chip y el bloque hay un problema invisible.",                                  # b45
    "Ninguna de las dos caras es perfectamente lisa. Quedan huequitos con aire, y el aire frena el calor.",  # b46
    "Normalmente se rellenan con una pasta. Acá no alcanza.",                                     # b47
    "Así que usas metal líquido: metales que, a temperatura ambiente, son líquidos, y pasan el calor muchísimo mejor.",  # b48
    "Nuevo problema: también conduce electricidad. Si una gota se escapa sobre la placa, la arruina.",  # b49
    "Así que lo encierras con un anillo de esponja. A Sony le llevó dos años.",                   # b50
    # 6 aire y polvo
    "Las aletas todavía necesitan aire que se lleve el calor.",                                   # b51
    "Pones un ventilador enorme, que chupa aire por los dos lados a la vez.",                     # b52
    "El aire frío entra por adelante, pasa por las aletas, y sale caliente por atrás.",           # b53
    "Pero con el aire entra polvo, y el polvo tapa las aletas.",                                  # b54
    "Así que haces dos agujeros donde el polvo se junta solo, y se limpian con una aspiradora.",  # b55
    # 7 entrada y salida
    "Falta que el juego te escuche.",                                                             # b56
    "Cuando aprietas un botón del control, sale una señal por radio.",                            # b57
    "Una antena en la consola la recibe, y se la pasa al cerebro que piensa.",                    # b58
    "Falta que el juego se vea: la imagen terminada sale por un cable hacia la tele.",            # b59
    "Y falta la lectora de discos, en su propia caja, con dos capas contra el ruido.",            # b60
    "Lo que lee, primero lo copia a la memoria rápida.",                                          # b61
    "Ahora tapas todo con dos paneles blancos, que salen sin herramientas.",                      # b62
    # 8 recorrido
    "Mira lo que pasa cuando aprietas saltar.",                                                   # b63
    "La señal viaja por radio hasta la antena.",                                                  # b64
    "El que piensa decide que tu personaje salta.",                                               # b65
    "Busca en la mesa lo que necesita, y si falta algo, lo trae de la memoria rápida.",           # b66
    "Le pasa la lista al que dibuja, que pinta ocho millones de puntos.",                         # b67
    "La imagen sale por el cable, y tu personaje salta.",                                         # b68
    "Todo eso, en una fracción de segundo.",                                                      # b69
    "Mientras, la fuente alimenta, el metal líquido saca el calor, y el ventilador lo echa afuera.",  # b70
    "Felicitaciones: acabas de armar una PlayStation 5.",                                         # b71
    "Y en el fondo, lo único que hace son cuentas. Igual que esto:",                              # b72
]

# primer bloque de cada sección (antes de ellos va una pausa más larga)
SECCION = [6, 15, 20, 32, 38, 51, 56, 63, 71]
