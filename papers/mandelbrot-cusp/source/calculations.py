"""Regenerate the tables and check the first crossing with two arithmetic methods."""
from decimal import Decimal as D, localcontext
from pathlib import Path
import csv
import mpmath as mp
ROOT = Path(__file__).resolve().parent
EXP = (1, 2, 4, 6, 8)

def orbit(j, digits=80):
    with localcontext() as ctx:
        ctx.prec = digits
        e = D(10) ** (-j)
        c = D('.25') + e
        z = [D(0)]
        while z[-1] <= 2:
            z.append(z[-1]*z[-1] + c)
        return z

def run():
    mp.mp.dps=105
    rows = []
    for j in EXP:
        z = orbit(j)
        n = len(z)-1
        indices = [k for k,v in enumerate(z[1:],1) if D('.4') <= v <= D('.6')]
        band = len(indices)
        if j == 4:
            assert indices == list(range(6,301))
        assert n == {1:8, 2:30, 4:312, 6:3140, 8:31414}[j]
        e = mp.mpf(10)**(-j)
        h = mp.sqrt(e)
        c = mp.mpf('.25')+e
        x = mp.mpf(0)
        count = total = 0
        while x<=2:
            last=x
            x=x*x+c
            count+=1
            total+=int(abs(x-mp.mpf('.5'))<=mp.mpf('.1'))
        assert count==n and total==band
        assert abs(x-mp.mpf(str(z[-1])))<mp.mpf('1e-56')
        assert abs(last-mp.mpf(str(z[-2])))<mp.mpf('1e-56')
        assert z[-2] <= 2 < z[-1]
        delta = mp.atan(2*h)/h
        pole = mp.pi/h-delta
        time = (mp.atan(3/(2*h))+mp.atan(1/(2*h)))/h
        assert abs(time - (pole-mp.atan(2*h/3)/h))<mp.mpf('1e-95')
        for t,v in [(0,0),(time,2)]:
            assert abs(mp.mpf('.5')-h*mp.cot(h*(t+delta))-v)<mp.mpf('1e-94')
        vals=[last,x,n*h,100*abs(n*h/mp.pi-1),delta,time,pole,mp.pi/h]
        rows.append([f'1e-{j}',n,band]+[mp.nstr(v,25) for v in vals])
        print(*rows[-1])
    with (ROOT/'results.csv').open('w', newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['epsilon','N','band_count','z_before','z_escape','estimate_pi','relative_error_percent','delta','T2','T_infinity','pi_over_h'])
        w.writerows(rows)
    with (ROOT/'first_eight.csv').open('w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['n','z_n'])
        w.writerows(enumerate(orbit(1)))
if __name__=='__main__':
    run()
