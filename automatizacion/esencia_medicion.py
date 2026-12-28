#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recolecta métricas disponibles para publicaciones editoriales; fallos parciales quedan registrados."""
import os,json,datetime as dt,urllib.request,urllib.parse,urllib.error
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DIR=ROOT/"contenido"/"esencia"
TOKEN=os.environ["META_PAGE_TOKEN"]; API=os.getenv("META_GRAPH_VERSION","v26.0")
def get(path,params=None):
    d=dict(params or {}); d["access_token"]=TOKEN
    url=f"https://graph.facebook.com/{API}/{path}?"+urllib.parse.urlencode(d)
    try:
        with urllib.request.urlopen(url,timeout=90) as r:return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:raise RuntimeError(e.read().decode()[:400])
def main():
    state=json.loads((DIR/"estado_publicacion.json").read_text("utf-8")) if (DIR/"estado_publicacion.json").exists() else {}
    report={"generated_at":dt.datetime.now(dt.timezone.utc).isoformat(),"posts":{},"warnings":[]}
    for pid,ids in state.items():
        row={}
        for network,key,metrics in [
            ("facebook","facebook","post_impressions,post_engaged_users,post_reactions_by_type_total"),
            ("instagram","instagram","reach,likes,comments,shares,saved,views")
        ]:
            if not ids.get(key):continue
            try:
                row[network]=get(ids[key]+"/insights",{"metric":metrics})
            except Exception as e:report["warnings"].append(f"{pid}/{network}: {str(e)[:250]}")
        report["posts"][pid]=row
    folder=DIR/"metricas"; folder.mkdir(parents=True,exist_ok=True)
    name=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")+".json"
    (folder/name).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"Métricas guardadas: {name}; publicaciones analizadas: {len(report['posts'])}; avisos: {len(report['warnings'])}")
if __name__=="__main__":main()
