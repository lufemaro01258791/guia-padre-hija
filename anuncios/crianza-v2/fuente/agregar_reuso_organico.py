import json, os, shutil, subprocess, urllib.parse
from PIL import Image, ImageFilter
R='/home/claude/guia-padre-hija'
cal_p=R+'/contenido/calendario.json'
cal=json.load(open(cal_p,encoding='utf-8'))
ids={e['id'] for e in cal}
LAND='https://lufemaro01258791.github.io/guia-padre-hija/'
def wa(ref):
    t='Hola, quiero la guía «Criar a mi hija». Ref: '+ref
    return 'https://wa.me/573117082179?text='+urllib.parse.quote(t,safe='')
BLOQUE=("━━━━━━━━━━━━━━\n📘 GUÍA PARA PAPÁS QUE CRÍAN A UNA HIJA\n✅ 68 páginas y 15 capítulos\n✅ 5 bonos para imprimir y llenar a mano\n"
        "✅ Descarga digital al instante\n✅ Garantía de 7 días\n💰 $24.900 COP · pago único\n\nℹ️ Material educativo: no reemplaza a un profesional.\n\n")
def textos(cuerpo,i):
    fb=cuerpo+"\n\n"+BLOQUE+"👉 Link en el primer comentario\n💬 O escribe GUÍA por WhatsApp: 311 708 2179\n\n#crianza #papayhija #paternidad #consejosparapadres"
    ig=cuerpo+"\n\n"+BLOQUE+"👉 Link en la bio del perfil\n💬 O escribe GUÍA por WhatsApp: 311 708 2179\n\n#crianza #papayhija #paternidad #disciplinapositiva #consejosparapadres #hijas"
    gr=cuerpo+"\n\n"+BLOQUE+"💬 O escribe GUÍA por WhatsApp: 311 708 2179\n\n#crianza #papayhija #paternidad #consejosparapadres"
    return fb,ig,gr
def com(net,tema,i):
    pre={'facebook':'FB','instagram':'IG'}[net]
    return ("📘 Guía para papás que crían a una hija\n\n👉 Mira qué incluye la guía:\n"
            f"{LAND}?utm_source={net}&utm_medium=organic&utm_campaign=guia_padre_hija&utm_content={tema}_{i}\n\n💬 O escríbenos por WhatsApp:\n{wa(pre+'-'+i)}")

V='anuncios/crianza-v2/'
piezas=[
 dict(id='X01',fecha='2026-12-24',fmt='reel',tema='F',fuente='Video F · «Eres el peor papá del mundo» (Flow)',
      src=V+'video/FLOW1_padre_hija_9x16.mp4',cover=V+'video/FLOW1_padre_hija_9x16_miniatura.jpg',
      cuerpo="🗣️ «Eres el peor papá del mundo.»\n\nEs una frase que puede aparecer cuando una hija está enojada, y ese momento pide respirar antes de contestar.\n\nLa guía trae qué decir y qué hacer: el capítulo 3, Confianza y comunicación (página 11), y el Bono 2 con 50 frases para conectar.\n\nEscena creada con IA.\n\n💭 ¿Qué le responderías?",
      estado="🗣️ «Eres el peor papá del mundo.»\n\nEscríbeme GUÍA y te cuento qué trae la guía para papás que crían a una hija. Garantía de 7 días."),
 dict(id='X02',fecha='2026-12-25',fmt='image',tema='Q',fuente='Cita Q · «No quiero hablar»',src=V+'CITA_noquierohablar_4x5.jpg',
      cuerpo="Cuando dice «no quiero hablar», respétalo, pero deja la puerta abierta. Presionar hace que se cierre más.\n\nEn la guía hay una página para ese momento: capítulo 3, Confianza y comunicación (página 11).\n\n💭 ¿Qué haces tú para dejar la puerta abierta?",
      estado="Cuando dice «no quiero hablar», respétalo, pero deja la puerta abierta.\n\nEscríbeme GUÍA y te cuento qué trae la guía. Garantía de 7 días."),
 dict(id='X03',fecha='2026-12-26',fmt='image',tema='Q',fuente='Cita Q · Lado a lado',src=V+'CITA_ladoalado_4x5.jpg',
      cuerpo="Las conversaciones importantes rara vez salen cara a cara. Salen lado a lado: en el carro, caminando, lavando platos o antes de dormir con la luz apagada.\n\nEl Bono 2 de la guía trae 50 frases para conectar cuando está triste, enojada o con miedo.\n\n💭 ¿Dónde tienen ustedes sus mejores conversaciones?",
      estado="Las conversaciones importantes rara vez salen cara a cara. Salen lado a lado.\n\nEscríbeme GUÍA y te cuento qué trae la guía. Garantía de 7 días."),
 dict(id='X04',fecha='2026-12-27',fmt='image',tema='G',fuente='Guía G · ¿Por dónde empiezo?',src='anuncios/crianza-v2/bot/BOT_04_por_donde_empiezo.jpg',
      cuerpo="📖 ¿Por dónde empiezo? Abre la página que necesites.\n\n• Se cierra y dice «no quiero hablar»: p. 11\n• Mañanas y noches sin pelea: p. 15\n• Peinado, higiene y ropa: p. 24\n• Poner límites sin gritar: p. 45\n• 10 minutos al día sin pantallas: p. 53\n• Tu red de apoyo y tu cuidado: p. 59\n\n💭 ¿Cuál de estas páginas abrirías primero?",
      estado="📖 ¿Por dónde empiezo? La guía tiene una página para cada momento.\n\nEscríbeme GUÍA y te cuento. Garantía de 7 días."),
 dict(id='X05',fecha='2026-12-28',fmt='image',tema='Q',fuente='Cita Q · No hace falta ser perfecto',src=V+'CITA_perfecto_4x5.jpg',
      cuerpo="No hace falta ser un papá perfecto. Hacen falta frases a la mano y diez minutos al día.\n\nLa guía trae la regla de los 10 minutos al día sin pantallas (página 53) y 50 frases para conectar (Bono 2).\n\n💭 ¿Qué harías hoy en 10 minutos?",
      estado="No hace falta ser un papá perfecto. Hacen falta frases a la mano y diez minutos al día.\n\nEscríbeme GUÍA y te cuento. Garantía de 7 días."),
 dict(id='X06',fecha='2026-12-29',fmt='image',tema='G',fuente='Guía G · Una página por dentro',src='anuncios/crianza-v2/bot/BOT_08_pagina_por_dentro.jpg',
      cuerpo="📄 Así es una página por dentro: la 14 de la guía.\n\nTrae tres momentos de conexión al día y qué hacer cuando te equivocas: calmarte primero, nombrar lo que pasó, pedir disculpas sin «peros» y preguntarle cómo se sintió.\n\n💭 ¿Cuál de esos pasos te cuesta más?",
      estado="📄 Una página real de la guía, la 14.\n\nEscríbeme GUÍA y te cuento qué más trae. Garantía de 7 días."),
 dict(id='X07',fecha='2026-12-30',fmt='image',tema='G',fuente='Guía G · 5 bonos para imprimir',src='anuncios/crianza-v2/bot/BOT_05_cinco_bonos.jpg',
      cuerpo="🖨️ 5 bonos para imprimir y llenar a mano (39 páginas):\n\n• Planificador de rutinas (9 p.)\n• 50 frases para conectar (7 p.)\n• 45 actividades padre e hija (7 p.)\n• Guía de disciplina positiva (8 p.)\n• Cuaderno de bienestar del padre (8 p.)\n\nVienen incluidos en el mismo pago.\n\n💭 ¿Cuál imprimirías primero?",
      estado="🖨️ 5 bonos para imprimir, incluidos en el mismo pago.\n\nEscríbeme GUÍA y te cuento. Garantía de 7 días."),
 dict(id='X08',fecha='2026-12-31',fmt='image',tema='G',fuente='Guía G · Qué trae la guía',src='anuncios/crianza-v2/bot/BOT_01_que_trae_la_guia.jpg',
      cuerpo="📘 Qué trae la guía «Criar a mi hija»:\n\n• 68 páginas en 15 capítulos con frases listas para usar\n• 5 bonos para imprimir (39 páginas)\n• Un plan de 30 días, un paso pequeño por día\n• 107 páginas en total, por un solo pago\n\n💭 ¿Qué te gustaría resolver primero?",
      estado="📘 68 páginas, 5 bonos y un plan de 30 días.\n\nEscríbeme GUÍA y te cuento. Garantía de 7 días."),
]
nuevas=[]
for p in piezas:
    i=p['id']; assert i not in ids, i
    d=f"{R}/contenido/media/{i}"; os.makedirs(d,exist_ok=True)
    if p['fmt']=='reel':
        out=d+'/reel.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',R+'/'+p['src'],'-c:v','libx264','-preset','medium','-crf','24','-pix_fmt','yuv420p','-profile:v','high','-c:a','aac','-b:a','96k','-movflags','+faststart',out],check=True)
        shutil.copy(R+'/'+p['cover'],d+'/cover.jpg')
        medios=[f'contenido/media/{i}/reel.mp4']; portada=f'contenido/media/{i}/cover.jpg'; est=medios[:]
    else:
        shutil.copy(R+'/'+p['src'],d+'/post.jpg')
        im=Image.open(d+'/post.jpg').convert('RGB')
        bg=im.resize((1080*1920//1350+1,1920)).filter(ImageFilter.GaussianBlur(40)).crop((0,0,1080,1920)) if False else im.resize((1536,1920)).filter(ImageFilter.GaussianBlur(40)).crop((228,0,1308,1920))
        bg.paste(im,(0,(1920-1350)//2)); bg.save(d+'/story.jpg',quality=88)
        medios=[f'contenido/media/{i}/post.jpg']; portada=None; est=[f'contenido/media/{i}/story.jpg']
    fb,ig,gr=textos(p['cuerpo'],i)
    t=p['tema']
    nuevas.append({'id':i,'fecha':p['fecha'],'hora':'16:30','formato':p['fmt'],'tema':t,'oferta':False,'fuente':p['fuente'],
      'medios':medios,'portada':portada,'whatsapp_estado_medios':est,'fecha_grupos':None,
      'enlace_landing':f"{LAND}?utm_source=facebook&utm_medium=organic&utm_campaign=guia_padre_hija&utm_content={t}_{i}",
      'enlace_whatsapp':wa('FB-'+i),'facebook':fb,'facebook_comentario':com('facebook',t,i),
      'instagram':ig,'instagram_comentario':com('instagram',t,i),'whatsapp_estado':p['estado'],'grupos':gr})
cal.extend(nuevas)
json.dump(cal,open(cal_p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('ok',len(cal))
