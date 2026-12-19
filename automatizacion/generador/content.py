# -*- coding: utf-8 -*-
"""Banco de contenido: 30 piezas para 30 días. Todo sale de la guía y los bonos (sin testimonios inventados)."""

PRICE = 24900
PRICE_TXT = '$24.900'
LAND = 'https://lufemaro01258791.github.io/guia-padre-hija/'
WA_NUM = '573117082179'
WA_SHOW = '311 708 2179'
PRODUCT = 'Criar a mi hija siendo padre soltero'

H_FRASES = ['#crianzarespetuosa', '#padresolteros', '#papasdehijas', '#comunicacionfamiliar', '#crianzapositiva']
H_MENS = ['#primeramenstruacion', '#papasdehijas', '#padresolteros', '#crianzarespetuosa', '#pubertad']
H_RUT = ['#rutinas', '#crianzarespetuosa', '#padresolteros', '#papasdehijas', '#regresoaclases']
H_LIM = ['#disciplinapositiva', '#limitessanos', '#padresolteros', '#papasdehijas', '#crianzarespetuosa']
H_CUERPO = ['#cuerposeguro', '#prevencion', '#papasdehijas', '#padresolteros', '#crianzarespetuosa']
H_VAC = ['#planesenfamilia', '#vacaciones', '#papasdehijas', '#padresolteros', '#tiempodecalidad']
H_GEN = ['#crianzarespetuosa', '#padresolteros', '#papasdehijas', '#paternidad', '#crianzapositiva']

LABEL_FRASES = 'Lo que puedes decir'

P = []


def add(**k):
    P.append(k)


# ---------------------------------------------------------------- SEMANA 1 · frases que sirven
add(id='R01', date='2026-12-18', kind='reel', tpl='frase', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Veo que estás muy molesta',
    hook='Tu hija te dice:', says='“Eres el peor papá.”',
    reply='“Veo que estás muy molesta. Cuando estés lista, me cuentas qué te dolió.”',
    cap_hook='Tu hija te dice “Eres el peor papá”. ¿Qué le respondes?',
    cap=['Las frases difíciles suelen esconder una necesidad: ser escuchada, descansar o sentirse segura. Responde primero a eso.',
         'Puedes decirle: “Veo que estás muy molesta. Cuando estés lista, me cuentas qué te dolió.”'],
    q='¿Cuál es la frase de tu hija que más te cuesta responder?')

add(id='I02', date='2026-12-19', kind='image', tpl='cita', tema='C', hash=H_FRASES,
    fuente='Capítulo 3 · Confianza y comunicación', q_src='¿Quieres que te escuche, que pensemos juntos',
    label='Antes de aconsejar, pregunta',
    title='“¿Quieres que te escuche, que pensemos juntos una solución o que te dé un abrazo?”',
    body='Casi todos los padres, cuando su hija cuenta un problema, saltan directo a la solución. A ella muchas veces solo le hace falta que la escuchen.',
    cap_hook='Antes de darle un consejo a tu hija, pregúntale esto.',
    cap=['“¿Quieres que te escuche, que pensemos juntos una solución o que te dé un abrazo?”',
         'Casi todos los padres, cuando su hija cuenta un problema, saltan directo a la solución. A ella muchas veces solo le hace falta que la escuchen.'],
    q='Cuando tu hija te cuenta un problema, ¿qué sueles darle primero: solución, escucha o abrazo?')

add(id='C03', date='2026-12-20', kind='carousel', tema='D', hash=H_VAC,
    fuente='Bono 3 · 45 actividades padre e hija', q_src='Hacer tres preguntas curiosas durante la cena',
    cap_hook='5 planes gratis para hacer con tu hija estas vacaciones.',
    cap=['Todos duran entre 15 y 30 minutos y no cuestan nada. Guarda la publicación y elige uno para hoy.',
         'Son 5 de las 45 actividades del Bono 3, organizadas en casa, conversación, aire libre, creatividad y rituales para fortalecer el vínculo.'],
    q='¿Cuál vas a probar primero?',
    slides=[
        dict(k='cover', kicker='Bono 3 · 45 actividades padre e hija', t='5 planes gratis para hacer con tu hija estas vacaciones',
             sub='De 15 a 30 minutos cada uno'),
        dict(k='big', n='1', t='Hacer tres preguntas curiosas durante la cena', chip='15 min · Gratis'),
        dict(k='big', n='2', t='Leer un cuento y cambiar el final', chip='15 min · Gratis'),
        dict(k='big', n='3', t='Dibujar cómo sería un día ideal', chip='30 min · Gratis'),
        dict(k='big', n='4', t='Dar un paseo y observar cinco cosas nuevas', chip='30 min · Gratis'),
        dict(k='big', n='5', t='Crear una caja de preguntas para conversar', chip='30 min · Gratis'),
        dict(k='cta', t='Hay 40 más en el Bono 3', sub='Con calendario de 4 semanas y para todos los ánimos', offer=False),
    ])

add(id='R04', date='2026-12-21', kind='reel', tpl='frase', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Estoy aquí cuando quieras',
    hook='Tu hija se encierra y dice:', says='“No quiero hablar.”',
    reply='“Está bien. Estoy aquí cuando quieras.”\n(y quédate cerca, sin presionar)',
    cap_hook='“No quiero hablar.” Qué responderle a tu hija sin presionarla.',
    cap=['Puedes decirle: “Está bien. Estoy aquí cuando quieras.” Y quédate cerca, sin presionar.',
         'Otra versión de la guía: “Está bien. No tienes que contarme ahora. Voy a estar en la sala; cuando quieras, aquí estoy.”'],
    q='¿Cómo reacciona tu hija cuando se cierra?')

add(id='C05', date='2026-12-22', kind='carousel', tema='C', hash=H_FRASES,
    fuente='Capítulo 3 · Confianza y comunicación', q_src='Escucha activa en cuatro gestos',
    cap_hook='Escucharla de verdad en 4 gestos.',
    cap=['1. Suelta lo que tienes en la mano.', '2. Ponte a su altura.', '3. Repite lo que entendiste.', '4. Haz una sola pregunta curiosa.',
         'Cada gesto está explicado con un ejemplo en el capítulo 3 de la guía.'],
    q='¿Cuál de los cuatro te cuesta más?',
    slides=[
        dict(k='cover', kicker='Capítulo 3 · Confianza y comunicación', t='Escucha activa en 4 gestos', sub='Para cuando tu hija te cuenta algo'),
        dict(k='steps', n='1', t='Suelta lo que tienes en la mano', body='Celular abajo, televisor apagado. Aunque sean cinco minutos.'),
        dict(k='steps', n='2', t='Ponte a su altura', body='Si es pequeña, agáchate. Si es mayor, siéntate a su lado.'),
        dict(k='steps', n='3', t='Repite lo que entendiste', body='Te corregirá si te equivocaste, y sabrá que la escuchaste.',
             say='“Entonces te sentiste dejada de lado cuando no te invitaron.”'),
        dict(k='steps', n='4', t='Haz una sola pregunta curiosa', body='Una sola. No un interrogatorio.',
             say='“¿Qué fue lo más difícil de eso?”'),
        dict(k='cta', t='Hay 50 frases en el Bono 2', sub='Para cuando está triste, enojada o con miedo', offer=False),
    ])

add(id='I06', date='2026-12-23', kind='image', tpl='frase', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Para mí eres valiosa tal como eres',
    says='“Me siento fea.”',
    reply='“Gracias por decírmelo. Para mí eres valiosa tal como eres. ¿Qué pasó hoy que te hizo sentir así?”',
    cap_hook='“Me siento fea.” Tu hija te lo dice y no sabes qué responder.',
    cap=['Puedes empezar por agradecerle que te lo cuente: “Gracias por decírmelo. Para mí eres valiosa tal como eres. ¿Qué pasó hoy que te hizo sentir así?”',
         'La pregunta final abre la conversación sobre lo que pasó, sin discutir su imagen.'],
    q='¿Te ha dicho algo parecido? ¿Cómo respondiste?')

add(id='I07', date='2026-12-24', kind='image', tpl='cita', tema='D', hash=H_GEN,
    fuente='Capítulo 1 · Lo que tu hija más necesita de ti', q_src='Presencia, no perfección',
    label='Esta Nochebuena',
    title='Presencia, no perfección.',
    body='Diez minutos de atención real, sin celular en la mano, valen más que dos horas a medias. Tu hija no recuerda si la casa estaba ordenada; recuerda si te interesaste por ella.',
    cap_hook='Esta noche no tiene que salir perfecta.',
    cap=['Diez minutos de atención real, sin celular en la mano, valen más que dos horas a medias.',
         'Tu hija no recuerda si la casa estaba ordenada. Recuerda si te interesaste por ella.',
         'Feliz Nochebuena.'],
    q='¿Cuál es el momento que más disfrutas con tu hija en estas fechas?')

add(id='R08', date='2026-12-25', kind='reel', tpl='frase', tema='D', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Es normal extrañarla',
    hook='Si hoy tu hija extraña a mamá:', says='“Extraño a mamá.”',
    reply='“Es normal extrañarla. Puedes decírmelo cuando quieras; aquí hay espacio para eso.”',
    cap_hook='En fechas como hoy, la ausencia de mamá puede notarse más.',
    cap=['Si tu hija te dice “Extraño a mamá”, puedes responder: “Es normal extrañarla. Puedes decírmelo cuando quieras; aquí hay espacio para eso.”',
         'La guía lo resume así: valida lo que siente, sea tristeza, rabia, culpa o extrañar. Todo es válido. Y evita hablar mal de su mamá delante de ella.',
         'Si la tristeza dura varias semanas, conviene buscar apoyo profesional.'],
    q='¿Cómo acompañas a tu hija cuando extraña?')

# ---------------------------------------------------------------- SEMANA 2 · qué incluye + reparar + pausa
add(id='C09', date='2026-12-26', kind='carousel', tema='D', hash=H_GEN, offer=True,
    fuente='Guía + 5 bonos', q_src=None,
    cap_hook='Esto es lo que trae «Criar a mi hija siendo padre soltero».',
    cap=['Una guía de 68 páginas en 15 capítulos, para abrirla según lo que estés viviendo: las mañanas, el “no quiero hablar”, la primera menstruación, los límites sin gritar.',
         'Y 5 bonos de 39 páginas en total, para imprimir y llenar a mano.',
         f'Precio: {PRICE_TXT} COP, pago único. Garantía de 7 días: si no es lo que esperabas, escríbenos por WhatsApp. La descarga es al instante, apenas se aprueba el pago.'],
    q='¿Qué momento con tu hija quisieras tener más resuelto?',
    slides=[
        dict(k='cover', kicker='Guía + 5 bonos', t='Una guía para abrir cuando la necesites', sub='68 páginas · 15 capítulos · 5 bonos para imprimir'),
        dict(k='list', t='Algunos de los 15 capítulos', items=[
            'Confianza y comunicación', 'Rutinas que sí funcionan', 'Emociones: enseñarle a sentir sin explotar',
            'Pubertad y primera menstruación', 'Cuerpo seguro y mundo digital', 'Límites y disciplina positiva']),
        dict(k='list', t='Y también', items=[
            'Mamá no está: cómo hablarlo con verdad', 'Autoestima e imagen corporal', 'Adolescencia: soltar sin soltarla',
            'Tu red de apoyo y tu cuidado', 'Plan de 30 días']),
        dict(k='list', t='Los 5 bonos para imprimir', items=[
            'Bono 1 · Planificador de rutinas', 'Bono 2 · 50 frases para conectar', 'Bono 3 · 45 actividades padre e hija',
            'Bono 4 · Guía de disciplina positiva', 'Bono 5 · Cuaderno de bienestar del padre']),
        dict(k='cta', t='Pago único y garantía de 7 días', sub='Si no es lo que esperabas, nos escribes por WhatsApp y te devolvemos tu dinero', offer=True),
    ])

add(id='R10', date='2026-12-27', kind='reel', tpl='pasos', tema='D', hash=H_GEN,
    fuente='Capítulo 5 · Emociones', q_src='La pausa del papá',
    hook='La pausa del papá: qué hacer cuando sientes que vas a explotar',
    steps=[('Respira lento, tres veces', ''),
           ('Dilo en voz alta', '“Estoy muy molesto, necesito dos minutos para calmarme y luego hablamos.”'),
           ('Aléjate un momento', 'A un lugar seguro: lávate la cara o toma agua.'),
           ('Vuelve con voz baja', 'Retoma la conversación con calma.')],
    cap_hook='La pausa del papá: 4 pasos para cuando sientes que vas a explotar.',
    cap=['1. Respira lento, tres veces.',
         '2. Dilo en voz alta: “Estoy muy molesto, necesito dos minutos para calmarme y luego hablamos.”',
         '3. Aléjate un momento a un lugar seguro, lávate la cara o toma agua.',
         '4. Vuelve y retoma la conversación con voz baja.',
         'Los golpes, insultos, amenazas y humillaciones enseñan miedo, no conducta, y dañan la confianza que estás construyendo.'],
    q='¿Cuál es tu señal de que necesitas una pausa?')

add(id='C11', date='2026-12-28', kind='carousel', tema='C', hash=H_FRASES,
    fuente='Capítulo 3 · Confianza y comunicación', q_src='Pide disculpas sin “peros”',
    cap_hook='Perdiste la paciencia con tu hija. Así se repara.',
    cap=['Todos los padres pierden la paciencia alguna vez. Lo que marca la diferencia es lo que haces después. Reparar le enseña a tu hija que equivocarse no rompe una relación.',
         '1. Cálmate primero. 2. Nombra lo que pasó. 3. Pide disculpas sin “peros”. 4. Pregúntale cómo se sintió y escúchala.'],
    q='¿Alguna vez le has pedido disculpas a tu hija? ¿Cómo lo hiciste?',
    slides=[
        dict(k='cover', kicker='Capítulo 3 · Confianza y comunicación', t='Perdiste la paciencia con tu hija. Así se repara', sub='4 pasos para después del enojo'),
        dict(k='steps', n='1', t='Cálmate primero', body='No repares en medio del enojo.'),
        dict(k='steps', n='2', t='Nombra lo que pasó', body='Di con claridad lo que pasó.', say='“Te grité, y eso no estuvo bien.”'),
        dict(k='steps', n='3', t='Pide disculpas sin “peros”', body='Una disculpa simple, sin condiciones.', say='“Lo siento. No debí hablarte así.”'),
        dict(k='steps', n='4', t='Pregúntale cómo se sintió y escúchala', body='Cuéntale qué harás distinto.'),
        dict(k='quote', t='“Estaba cansado y molesto, pero eso no justifica cómo te hablé. Lo siento. Voy a intentar manejarlo mejor.”', label='Lo que puedes decir'),
        dict(k='cta', t='Todo el capítulo 3 está en la guía', sub='Más los 5 bonos para imprimir', offer=False),
    ])

add(id='I12', date='2026-12-29', kind='image', tpl='frase', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='quiero entenderte, aunque me demore',
    says='“Nadie me entiende.”',
    reply='“Cuéntame lo que sientes; quiero entenderte, aunque me demore.”',
    cap_hook='“Nadie me entiende.” Una respuesta para cuando tu hija se siente sola con lo que le pasa.',
    cap=['Puedes decirle: “Cuéntame lo que sientes; quiero entenderte, aunque me demore.”',
         'Las frases difíciles suelen esconder una necesidad: ser escuchada, descansar o sentirse segura.'],
    q='¿Qué le dices tú cuando siente que nadie la entiende?')

add(id='R13', date='2026-12-30', kind='reel', tpl='frase', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Hoy fue un día pesado',
    hook='Tu hija llega diciendo:', says='“Todo me sale mal.”',
    reply='“Hoy fue un día pesado. ¿Qué fue lo más difícil? ¿Qué salió bien, aunque sea pequeño?”',
    cap_hook='“Todo me sale mal.” Qué decirle a tu hija después de un mal día.',
    cap=['Prueba con: “Hoy fue un día pesado. ¿Qué fue lo más difícil? ¿Qué salió bien, aunque sea pequeño?”',
         'Primero reconoces el día. Después la ayudas a encontrar algo que sí funcionó.'],
    q='¿Qué es lo mejor y lo más difícil del día de tu hija hoy?')

add(id='I14', date='2026-12-31', kind='image', tpl='cita', tema='D', hash=H_GEN,
    fuente='Capítulo 11 · Autoestima e imagen corporal', q_src='No necesitas ser perfecta para que te quiera',
    label='Para cerrar el año',
    title='“No necesitas ser perfecta para que te quiera. Te quiero incluso en los días difíciles.”',
    body='Una frase para decirle a tu hija esta noche o en cualquier otra.',
    cap_hook='Una frase para cerrar el año con tu hija.',
    cap=['“No necesitas ser perfecta para que te quiera. Te quiero incluso en los días difíciles.”',
         'Dila con tus propias palabras. Una frase sincera pesa más que una perfecta.'],
    q='¿Qué frase le quieres decir a tu hija en este nuevo año?')

# ---------------------------------------------------------------- SEMANA 3 · año nuevo, plan, límites
add(id='C15', date='2027-01-01', kind='carousel', tema='D', hash=H_GEN,
    fuente='Capítulo 15 · Plan de 30 días', q_src='Diez minutos de su juego favorito',
    cap_hook='Año nuevo: tu primera semana con tu hija, paso a paso.',
    cap=['El plan de 30 días de la guía propone un paso pequeño por día, de 5 a 15 minutos. Esta es la semana 1, la de conexión.',
         'Si un día no puedes, sigue con el siguiente.'],
    q='¿Con cuál día vas a empezar?',
    slides=[
        dict(k='cover', kicker='Capítulo 15 · Plan de 30 días', t='Semana 1: conexión', sub='Un paso por día, de 5 a 15 minutos'),
        dict(k='steps', pre='Día', n='1', t='Pregúntale en la cena', body='Una pregunta con dos partes.', say='“¿Qué fue lo mejor y lo más difícil de tu día?”'),
        dict(k='steps', pre='Día', n='2', t='Diez minutos de su juego favorito', body='Sin pantallas, siguiendo su guía.'),
        dict(k='steps', pre='Día', n='3', t='Déjale una nota en la mochila', body='Una línea basta.'),
        dict(k='steps', pre='Día', n='4', t='Practica una frase de validación', body='Elige una del capítulo 3 y úsala hoy.'),
        dict(k='steps', pre='Día', n='5', t='Pregunta', body='Y escucha la respuesta completa.', say='“¿Hay algo que quieras que yo entienda mejor?”'),
        dict(k='steps', pre='Día', n='6', t='Una actividad elegida por ella', body='Las ideas están en el Bono 3.'),
        dict(k='steps', pre='Día', n='7', t='Anota una cosa que funcionó', body='Una sola, de esta semana.'),
        dict(k='cta', t='Quedan 3 semanas en la guía', sub='Rutinas, emociones y cuerpo, límites y tu red', offer=False),
    ])

add(id='R16', date='2027-01-02', kind='reel', tpl='frase', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Voy a escucharte antes de responder',
    hook='Tu hija protesta:', says='“No es justo.”',
    reply='“Cuéntame qué te parece injusto. Voy a escucharte antes de responder.”',
    cap_hook='“No es justo.” Cómo responder sin entrar en la discusión.',
    cap=['Puedes decirle: “Cuéntame qué te parece injusto. Voy a escucharte antes de responder.”',
         'Escuchar antes de responder no significa aprobar. Significa que ella sabe que te importa lo que piensa.'],
    q='¿Cuándo fue la última vez que tu hija dijo “no es justo”?')

add(id='C17', date='2027-01-03', kind='carousel', tema='D', hash=H_LIM,
    fuente='Bono 4 · Guía de disciplina positiva', q_src='Marca el límite',
    cap_hook='Poner un límite sin gritar: 4 pasos y un ejemplo.',
    cap=['1. Describe. 2. Conecta. 3. Marca el límite. 4. Enseña y repara.',
         'Primero se conecta y después se corrige. Cuando tu hija se siente escuchada, escucha mejor.',
         'El ejemplo completo y 10 situaciones frecuentes están en el Bono 4.'],
    q='¿Qué límite es el que más te cuesta sostener en casa?',
    slides=[
        dict(k='cover', kicker='Bono 4 · Guía de disciplina positiva', t='Poner un límite sin gritar: 4 pasos', sub='Con un ejemplo real'),
        dict(k='steps', n='1', t='Describe', body='Habla de la conducta sin etiquetar a tu hija.', say='“Los juguetes quedaron en el pasillo.”'),
        dict(k='steps', n='2', t='Conecta', body='Reconoce la emoción o necesidad sin aprobar el daño.', say='“Sé que querías seguir jugando.”'),
        dict(k='steps', n='3', t='Marca el límite', body='Di con claridad qué debe detenerse o cambiar.', say='“El pasillo debe quedar libre para caminar.”'),
        dict(k='steps', n='4', t='Enseña y repara', body='Ofrece una acción concreta y acorde a su edad.', say='“Guardemos juntos los juguetes y luego eliges otro juego.”'),
        dict(k='quote', t='Primero se conecta y después se corrige. Cuando tu hija se siente escuchada, escucha mejor.', label='Idea clave'),
        dict(k='cta', t='Hay 10 situaciones frecuentes en el Bono 4', sub='Con qué decir, consecuencias que enseñan y cómo reparar', offer=False),
    ])

add(id='I18', date='2027-01-04', kind='image', tpl='frase', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Te doy espacio',
    says='“Déjame en paz.”',
    reply='“Te doy espacio. Estoy en la sala; cuando quieras, hablamos.”',
    cap_hook='“Déjame en paz.” Dar espacio también es una forma de acompañar.',
    cap=['Puedes responder: “Te doy espacio. Estoy en la sala; cuando quieras, hablamos.”',
         'Le dices dónde estás y que la conversación sigue abierta.'],
    q='¿Cómo manejas los portazos y los silencios?')

add(id='C19', date='2027-01-05', kind='carousel', tema='D', hash=H_CUERPO,
    fuente='Capítulo 8 · Cuerpo seguro y mundo digital', q_src='Tu cuerpo es tuyo',
    cap_hook='Las 6 reglas del cuerpo seguro que tu hija debe conocer.',
    cap=['Dilas muchas veces, con tus palabras y según su edad. Están explicadas en el capítulo 8 de la guía, junto con el mapa de adultos de confianza y una palabra clave familiar.'],
    q='¿Ya hablaste con tu hija sobre estas reglas?',
    slides=[
        dict(k='cover', kicker='Capítulo 8 · Cuerpo seguro y mundo digital', t='6 reglas del cuerpo seguro que tu hija debe conocer', sub='Para decirlas muchas veces, con tus palabras'),
        dict(k='steps', n='1', t='Tu cuerpo es tuyo', body='Nadie puede tocarlo ni pedirte que lo muestres si tú no quieres.'),
        dict(k='steps', n='2', t='Usa los nombres correctos del cuerpo', body='Con palabras claras puede contar con claridad si algo pasa.'),
        dict(k='steps', n='3', t='No hay secretos sobre el cuerpo', body='Ningún adulto debe pedirle a una niña que guarde un secreto de sus padres.'),
        dict(k='steps', n='4', t='Puedes decir NO, incluso a un adulto', body='No la obligues a dar besos o abrazos: puede saludar con la mano o chocando la mano.'),
        dict(k='steps', n='5', t='Si algo te incomoda, cuéntalo', body='Y si el primer adulto no te cree, díselo a otro.'),
        dict(k='steps', n='6', t='Nunca estarás en problemas por contármelo', body='Dilo muchas veces, con tus palabras.'),
        dict(k='cta', t='El capítulo 8 trae más', sub='Mapa de adultos de confianza, palabra clave familiar y mundo digital', offer=False),
    ])

add(id='R20', date='2027-01-06', kind='reel', tpl='pasos', tema='B', hash=H_RUT,
    fuente='Capítulo 4 · Rutinas que sí funcionan', q_src='Cómo crear una rutina en cuatro pasos',
    hook='Mañanas sin peleas: cómo crear una rutina en 4 pasos',
    steps=[('Elige un solo momento difícil', 'Empieza por la mañana o por la noche.'),
           ('Escribe 3 a 5 pasos cortos', 'Por ejemplo, para la noche: mochila, baño, pijama, cuento, luz apagada.'),
           ('Hazla visible', 'Pégala en la pared. Si es mayor, deja que elija el orden.'),
           ('Pruébala 7 días y ajusta', 'Una rutina buena es la que se puede cumplir.')],
    cap_hook='Se acerca el regreso a clases. Así se crea una rutina en 4 pasos.',
    cap=['1. Elige un solo momento difícil. Empieza por la mañana o por la noche.',
         '2. Escribe 3 a 5 pasos cortos.',
         '3. Hazla visible: pégala en la pared. Si tu hija es mayor, déjala elegir el orden.',
         '4. Pruébala 7 días y ajusta. Una rutina buena es la que se puede cumplir.',
         'Incluye plantillas de mañana, tarde y noche en el Bono 1.'],
    q='¿Cuál es el momento más difícil de tu día con ella?')

add(id='C21', date='2027-01-07', kind='carousel', tema='D', hash=H_GEN, offer=True,
    fuente='Guía + 5 bonos', q_src=None,
    cap_hook='Si te pasa esto con tu hija, hay un capítulo para eso.',
    cap=['La guía está pensada para consultarla según lo que estés viviendo, sin leerla de corrido.',
         f'68 páginas, 15 capítulos y 5 bonos para imprimir. {PRICE_TXT} COP, pago único, con garantía de 7 días.'],
    q='¿Cuál de estas situaciones vives hoy?',
    slides=[
        dict(k='cover', kicker='Guía + 5 bonos', t='Si te pasa esto, abre esta página', sub='9 situaciones y el capítulo que las responde'),
        dict(k='list', t='Si te pasa esto', items=[
            'Las mañanas terminan en pelea → cap. 4', 'Se encierra y dice “no quiero hablar” → cap. 3',
            'Se acerca su primera menstruación → cap. 7', 'No sabes cómo peinarla → cap. 6', 'Quiere celular y redes → cap. 8']),
        dict(k='list', t='Y si también', items=[
            'Pregunta por su mamá → cap. 9', 'Quieres poner límites sin gritar → cap. 10',
            'Ya llegó la adolescencia → cap. 13', 'Estás agotado y sin apoyo → cap. 14']),
        dict(k='cta', t='Una guía para abrir cuando la necesites', sub='68 páginas + 5 bonos. Pago único y garantía de 7 días', offer=True),
    ])

add(id='I22', date='2027-01-08', kind='image', tpl='frase', tema='A', hash=H_MENS,
    fuente='Capítulo 7 · Pubertad y primera menstruación', q_src='Gracias por contármelo. Es normal',
    lab1='Ella te cuenta', says='Que le llegó la menstruación.', lab2='Tu primera reacción',
    reply='“Gracias por contármelo. Es normal, estás bien, y vamos a ver qué necesitas.”',
    cap_hook='Tu hija te cuenta que le llegó la menstruación. Lo primero que le dices importa.',
    cap=['La guía propone esto: “Gracias por contármelo. Es normal, estás bien, y vamos a ver qué necesitas.”',
         'Los dos mensajes más importantes: es normal y no hay razón para avergonzarse. Dilo con tu voz y con tu cara tranquila.'],
    q='¿Ya hablaste con tu hija sobre este tema?')

add(id='R23', date='2027-01-09', kind='reel', tpl='pasos', tema='A', hash=H_MENS,
    fuente='Capítulo 7 · Pubertad y primera menstruación', q_src='Tu cuerpo va a cambiar',
    hook='Menstruación: 3 charlas cortas, antes de que llegue',
    steps=[('Tu cuerpo va a cambiar', 'De 7 a 8 años. Es normal y señal de que crece bien.'),
           ('La menstruación', 'De 9 a 10 años, o cuando notes los primeros cambios.'),
           ('El plan práctico', 'Cuando se acerque: el kit y qué hacer si llega en el colegio.')],
    closing='Es normal. No hay razón para avergonzarse.',
    cap_hook='No esperes a que ocurra. Son 3 charlas cortas.',
    cap=['Si no se lo cuentas tú, se enterará por una amiga, un video o un susto. La guía propone tres charlas cortas, según la edad aproximada:',
         '1. Tu cuerpo va a cambiar (7 a 8 años).', '2. La menstruación (9 a 10 años, o cuando notes los primeros cambios).',
         '3. El plan práctico (cuando se acerque): el kit y qué hacer si llega en el colegio.',
         'Cada charla trae palabras sencillas en el capítulo 7.'],
    q='¿A qué edad crees que es mejor empezar?')

add(id='C24', date='2027-01-10', kind='carousel', tema='A', hash=H_MENS,
    fuente='Capítulo 7 · Pubertad y primera menstruación', q_src='El kit de la primera menstruación',
    cap_hook='El kit de la primera menstruación, en una lista.',
    cap=['Prepara dos: uno para la mochila y otro para el baño de la casa. Que lo vea con tiempo, que sepa dónde está y que lo sienta como algo suyo.',
         'La guía lo trae completo, con la nota que puedes dejarle adentro.'],
    q='¿Ya tienes armado el kit?',
    slides=[
        dict(k='cover', kicker='Capítulo 7 · Pubertad y primera menstruación', t='El kit de la primera menstruación', sub='8 cosas para preparar con tiempo'),
        dict(k='list', t='Para la mochila y el baño', items=[
            'Toallas higiénicas con alas, regulares y una más larga para la noche',
            'Dos mudas de ropa interior de repuesto, de color oscuro',
            'Una bolsa pequeña resellable para la ropa manchada',
            'Bolsitas o papel para desechar la toalla usada']),
        dict(k='list', t='Y además', items=[
            'Un neceser o bolsita opaca que quepa en la mochila',
            'Toallitas húmedas sin perfume (opcional)',
            'Bolsa de agua tibia o compresa térmica para los cólicos (para la casa)']),
        dict(k='quote', t='“Estoy orgulloso de ti. Si necesitas algo, solo dímelo.”', label='Una nota tuya, adentro del kit'),
        dict(k='cta', t='El capítulo 7 explica todo, paso a paso', sub='Con las palabras para cada edad', offer=False),
    ])

add(id='R25', date='2027-01-11', kind='reel', tpl='pasos', tema='B', hash=H_RUT,
    fuente='Capítulo 6 · Su cuidado diario', q_src='El pelo: de pesadilla a rutina',
    hook='Peinarla puede ser un momento de cariño, no de pelea',
    steps=[('Empieza por las puntas', 'Y sube poco a poco hacia la raíz.'),
           ('Peine de dientes anchos', 'Con crema para peinar o acondicionador.'),
           ('Sostén el pelo cerca de la raíz', 'Así el cuero cabelludo no siente el tirón.'),
           ('Una trenza suave antes de dormir', 'Evita los nudos de la mañana.')],
    cap_hook='Peinar a tu hija puede ser un momento de cariño, no de pelea.',
    cap=['La clave es no tirar:', '1. Empieza por las puntas y sube poco a poco hacia la raíz.',
         '2. Usa un peine de dientes anchos y crema para peinar o acondicionador.',
         '3. Sostén el pelo cerca de la raíz con la otra mano.',
         '4. Pelo largo: una trenza suave antes de dormir evita los nudos de la mañana.',
         'Para pelo rizado o crespo, desenrédalo húmedo, con producto y en secciones. El capítulo 6 trae también la trenza de tres paso a paso.'],
    q='¿Qué peinado le gusta a tu hija?')

add(id='I26', date='2027-01-12', kind='image', tpl='cita', tema='D', hash=H_GEN,
    fuente='Capítulo 15 · Plan de 30 días (día 3)', q_src='Déjale una nota en la mochila',
    label='Una nota para su mochila',
    title='“Estoy orgulloso de ti. Si necesitas algo, solo dímelo.”',
    body='Día 3 del plan de 30 días: déjale una nota en la mochila.',
    cap_hook='Una nota en la mochila de tu hija toma un minuto.',
    cap=['“Estoy orgulloso de ti. Si necesitas algo, solo dímelo.”',
         'Es el día 3 del plan de 30 días de la guía: déjale una nota en la mochila.'],
    q='¿Qué le escribirías hoy a tu hija?')

add(id='C27', date='2027-01-13', kind='carousel', tema='C', hash=H_FRASES,
    grupo_hook='Cuando tu hija pregunta por mamá: 4 respuestas posibles.',
    fuente='Capítulo 9 · Mamá no está', q_src='Lo que sí sé es que yo no me voy a ir',
    cap_hook='Cuando tu hija pregunta por mamá, estas son 4 respuestas de la guía.',
    cap=['Respuestas del capítulo 9, con la verdad que corresponda a su edad y sin culpar.',
         'Si la tristeza, la rabia o las pesadillas duran varias semanas, conviene buscar apoyo profesional. Pedir ayuda no significa que lo estés haciendo mal.'],
    q='¿Cuál de estas preguntas te ha hecho tu hija?',
    slides=[
        dict(k='cover', kicker='Capítulo 9 · Mamá no está', t='Cuando tu hija pregunta por mamá', sub='4 preguntas difíciles y qué responder', cover_note='“¿Va a volver?”'),
        dict(k='pair', says='“¿Va a volver?”', reply='“No lo sé. Lo que sí sé es que yo no me voy a ir.”'),
        dict(k='pair', says='“¿Fue mi culpa?”', reply='“No. Nunca. Esto es algo de los adultos.”'),
        dict(k='pair', says='“¿Por qué mamá no vive con nosotros?”', reply='“Es una decisión de adultos. Tú no tuviste nada que ver.”'),
        dict(k='pair', says='“¿Por qué los demás sí tienen mamá?”', reply='“Cada familia es distinta. La nuestra tiene mucho cariño, y hay otras personas que te quieren.”'),
        dict(k='cta', t='El capítulo 9 trae más', sub='Qué decir según tu situación y cómo preparar fechas difíciles', offer=False),
    ])

add(id='R28', date='2027-01-14', kind='reel', tpl='cambio', tema='C', hash=H_FRASES,
    fuente='Bono 2 · 50 frases para conectar', q_src='Veo que te dolió. Estoy aquí',
    hook='En lugar de… prueba…',
    pairs=[('“No llores por eso.”', '“Veo que te dolió. Estoy aquí.”'),
           ('“No es para tanto.”', '“Cuéntame qué fue lo más difícil para ti.”'),
           ('“Eres una exagerada.”', '“Esto te afectó mucho. Vamos a entenderlo.”')],
    cap_hook='3 frases que minimizan y qué decir en su lugar.',
    cap=['En lugar de “No llores por eso.”, prueba: “Veo que te dolió. Estoy aquí.”',
         'En lugar de “No es para tanto.”, prueba: “Cuéntame qué fue lo más difícil para ti.”',
         'En lugar de “Eres una exagerada.”, prueba: “Esto te afectó mucho. Vamos a entenderlo.”',
         'La conexión crece cuando tu hija se siente escuchada y, al mismo tiempo, encuentra límites claros y respetuosos.'],
    q='¿Cuál de las tres frases te sale sin pensar?')

add(id='C29', date='2027-01-15', kind='carousel', tema='D', hash=H_GEN, offer=True,
    fuente='Capítulo 15 · Plan de 30 días', q_src='Escríbele una carta corta a tu hija',
    cap_hook='El plan de 30 días con tu hija, visto en una sola mirada.',
    cap=['Cuatro semanas y un paso pequeño por día: conexión, rutinas, emociones y cuerpo, límites y tu red.',
         f'Está en el capítulo 15 de la guía, con casillas para marcar cada día. Guía + 5 bonos: {PRICE_TXT} COP, pago único y garantía de 7 días.'],
    q='¿Con qué semana vas a empezar?',
    slides=[
        dict(k='cover', kicker='Capítulo 15 · Plan de 30 días', t='El plan de 30 días con tu hija', sub='4 semanas, un paso pequeño por día'),
        dict(k='list', t='Semana 1: conexión', items=[
            'Día 1. Pregúntale en la cena por lo mejor y lo más difícil de su día', 'Día 3. Déjale una nota en la mochila', 'Día 6. Una actividad elegida por ella']),
        dict(k='list', t='Semana 2: rutinas', items=[
            'Día 9. Escribe la rutina en 4 pasos y pégala', 'Día 12. Acuerden las reglas de pantallas', 'Día 14. Reunión familiar de 10 minutos']),
        dict(k='list', t='Semana 3: emociones, cuerpo y seguridad', items=[
            'Día 16. Arma el kit de primera menstruación', 'Día 18. Repasa las seis reglas del cuerpo seguro', 'Día 20. Elijan una palabra clave familiar']),
        dict(k='list', t='Semana 4: límites y tu red', items=[
            'Día 22. Define de 3 a 5 reglas de la casa en positivo', 'Día 24. Practica la pausa del papá', 'Día 27. Cita padre e hija']),
        dict(k='quote', t='Día 30. Escríbele una carta corta a tu hija.', label='Para cerrar el mes'),
        dict(k='cta', t='El plan completo está en la guía', sub='Con casillas para marcar cada día', offer=True),
    ])

add(id='R30', date='2027-01-16', kind='reel', tpl='oferta', tema='D', hash=H_GEN, offer=True,
    fuente='Guía + 5 bonos', q_src=None,
    hook='Criar a una hija solo, sin ser experto, da miedo. Esta guía te da frases y un plan.',
    bullets=['68 páginas en 15 capítulos', '5 bonos para imprimir', 'Plan de 30 días', 'Garantía de 7 días'],
    cap_hook='Criar a una hija solo, sin ser experto, da miedo. Esta guía no te pide ser perfecto.',
    cap=['Te da herramientas concretas, frases que puedes usar hoy y un mapa de lo que viene en cada etapa.',
         f'68 páginas en 15 capítulos, 5 bonos para imprimir y un plan de 30 días. {PRICE_TXT} COP, pago único. Garantía de 7 días: escríbenos por WhatsApp.'],
    q='¿Qué es lo que más quisieras resolver con tu hija este año?')
