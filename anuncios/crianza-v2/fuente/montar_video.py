#!/usr/bin/env python3
"""Monta el video del anuncio: clip de Flow (720x1280) -> 1080x1920, subtítulos grandes,
tarjeta final de 4 s (CTWA_cierre_9x16.jpg) y sonido normalizado.

Uso:
  python3 montar_video.py clip.mp4 salida.mp4 "0,3,Eres el peor papá del mundo" "3,9,Veo que estás muy enojada.|Cuando quieras, me cuentas." ...
Cada cue es  inicio,fin,texto  (segundos; '|' = salto de línea; prefijos g: voz de la niña en dorado,
i: cuadro informativo, t: etiqueta pequeña arriba). También escribe salida_miniatura.jpg.
Variable CORTAR=seg recorta el clip antes de poner la tarjeta final (para reemplazar una tarjeta vieja).
"""
import os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
CIERRE = os.path.join(os.path.dirname(AQUI), "CTWA_cierre_9x16.jpg")
FUENTE = "Poppins"
DUR_CIERRE = 4.0


def t(seg):
    h, r = divmod(seg, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def hacer_ass(cues, ruta):
    enc = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,{FUENTE},76,&H00FFFFFF,&H00FFFFFF,&H00351A0B,&H96000000,-1,0,0,0,100,100,0,0,1,7,2,2,70,70,430,1
Style: Info,{FUENTE},62,&H00FFFFFF,&H00FFFFFF,&H00351A0B,&H00351A0B,-1,0,0,0,100,100,0,0,3,26,0,2,70,70,430,1
Style: Tag,{FUENTE},34,&H00FFFFFF,&H00FFFFFF,&H00351A0B,&H96000000,0,0,0,0,100,100,0,0,1,3,0,8,70,70,300,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    lin = []
    for ini, fin, txt in cues:
        estilo, pre = "Cap", ""
        if txt[:2] == "g:":   # voz de la niña, en dorado
            txt, pre = txt[2:], "{\\c&H006BD3FF&}"
        elif txt[:2] == "i:":  # cuadro informativo
            txt, estilo = txt[2:], "Info"
        elif txt[:2] == "t:":  # etiqueta pequeña arriba
            txt, estilo = txt[2:], "Tag"
        lin.append(f"Dialogue: 0,{t(ini)},{t(fin)},{estilo},,0,0,0,,{{\\fad(120,120)}}{pre}{txt.replace('|', chr(92) + 'N')}")
    open(ruta, "w", encoding="utf-8").write(enc + "\n".join(lin) + "\n")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    clip, salida, *crudos = sys.argv[1:]
    cues = []
    for c in crudos:
        a, b, txt = c.split(",", 2)
        cues.append((float(a), float(b), txt))
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", clip]).decode().strip())
    if os.environ.get("CORTAR"):   # recorta el clip (por ejemplo para quitar una tarjeta final vieja)
        dur = min(dur, float(os.environ["CORTAR"]))
    tiene_audio = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                                  "stream=codec_type", "-of", "csv=p=0", clip],
                                 capture_output=True).stdout.strip() != b""
    with tempfile.TemporaryDirectory() as tmp:
        ass = os.path.join(tmp, "cap.ass")
        hacer_ass(cues, ass)
        total = dur + DUR_CIERRE
        fc = (f"[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,fps=30,"
              f"ass={ass}:fontsdir=/usr/share/fonts/truetype/google-fonts[v0];"
              f"[1:v]scale=1080:1920,setsar=1,fps=30,fade=t=in:st=0:d=0.4[v1];"
              f"[v0][v1]concat=n=2:v=1:a=0,format=yuv420p[v];")
        if tiene_audio:
            fc += (f"[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur={DUR_CIERRE},"
                   f"afade=t=out:st={total-0.4:.2f}:d=0.4[a]")
        else:
            fc += f"anullsrc=r=44100:cl=stereo,atrim=0:{total}[a]"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-t", f"{dur:.2f}", "-i", clip, "-loop", "1", "-t", str(DUR_CIERRE), "-i", CIERRE,
               "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{total:.2f}",
               "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", salida]
        subprocess.run(cmd, check=True)
    mini = os.path.splitext(salida)[0] + "_miniatura.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.0", "-i", salida, "-frames:v", "1",
                    "-q:v", "2", mini], check=True)
    print(salida, os.path.getsize(salida) // 1024, "KB", "| miniatura:", mini)


if __name__ == "__main__":
    main()
