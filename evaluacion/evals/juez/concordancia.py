"""Calcula acuerdo exacto, ±1 y kappa ponderada cuadrática una vez haya datos humanos reales."""
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[2]

def kappa(a,b):
    if len(a)!=len(b) or not a:raise ValueError('series inválidas')
    k=5;n=len(a);t=[[0]*k for _ in range(k)]
    for x,y in zip(a,b):t[x-1][y-1]+=1
    pa=[sum(row)/n for row in t];pb=[sum(t[i][j] for i in range(k))/n for j in range(k)]
    obs=sum((i-j)**2*t[i][j]/n for i in range(k) for j in range(k))
    esp=sum((i-j)**2*pa[i]*pb[j] for i in range(k) for j in range(k))
    return round(1-obs/esp,4) if esp else 1.0

def comparar(xs,ys):
    return {'exacto':sum(x==y for x,y in zip(xs,ys))/len(xs),
            'mas_menos_uno':sum(abs(x-y)<=1 for x,y in zip(xs,ys))/len(xs),
            'kappa_cuadratica':kappa(xs,ys)}

def main():
    f=ROOT/'evals/juez/calificaciones_plantilla.csv';a=list(csv.DictReader(f.open()))
    keys=('integrante_leon','integrante_romina','juez_modelo')
    if any(not row[k].isdigit() for row in a for k in keys):
        print('NO CALCULADO: faltan dos valoraciones humanas reales y la calificación del juez.');return 2
    x=[[int(row[k]) for row in a] for k in keys]
    print('León–Romina',comparar(x[0],x[1]))
    print('Juez–León',comparar(x[2],x[0]))
    print('Juez–Romina',comparar(x[2],x[1]))
    return 0
if __name__=='__main__':raise SystemExit(main())
