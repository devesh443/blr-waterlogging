"""The numbers behind the W0 minimum. Made-up cities only: no waterlogging record is used or guessed.
Real input: days per year at or above 10/30/50/70/100 mm at gauge 43295, 2014-2025. The rest is ASSUMED and named.
Run: python3 minimum.py   (numpy + standard library, fixed seed, under 60 seconds on 4 cores)"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import time
from math import comb, log
from multiprocessing import Pool
from statistics import NormalDist
import numpy as np

T0 = time.time()
YEARS = np.arange(2014, 2026)
HELD = [2014, 2016, 2018, 2020, 2022, 2024]                      # fixed from rain counts alone
EDGE = [10, 30, 50, 70, 100, 160]
C = np.array([[30,39,23,43,37,30,41,43,45,30,36,26], [11,12,9,21,11,9,12,16,24,7,8,12],
              [6,3,1,10,2,2,5,8,9,4,4,5], [2,1,0,4,0,0,0,1,4,2,2,3], [1,0,0,1,0,0,0,0,2,0,1,1], [0]*12])
# long-run rain curve; the ends (0.1 and 1 mm, above 100 mm) are assumed
MM = np.log([.1, 1, 10, 30, 50, 70, 100, 140, 200, 300])
DAYS = np.array([110, 70, *C[:5].mean(1), .12, .02, .001])
Z = np.array([NormalDist().inv_cdf(1 - d / 365) for d in DAYS])
rain = lambda z: np.where(z < Z[0], -3., np.interp(z, Z, MM))    # normal score -> log mm

def city(rng, ok, rho, slope, press, null=False, attention=False):
    """One made-up city, all gauge days of 10 mm or more: up to 8 random levels of reporting are tried, and the first
    whose COUNTS satisfy ok() is kept. Returns reports[day, road], low ground, log rain, year; or None."""
    y = np.concatenate([np.full(C[j, i] - C[j+1, i], YEARS[i]) for i in range(12) for j in range(5)])
    g = np.concatenate([rng.uniform(log(EDGE[j]), log(EDGE[j+1]), C[j, i] - C[j+1, i]) for i in range(12) for j in range(5)])
    D, U = len(g), rng.integers(50, 180)                         # U = roads the press could name
    e = np.sqrt(.5) * (rng.normal(size=(D, 4))[:, rng.integers(0, 4, U)] + rng.normal(size=(D, U)))   # 4 city zones
    spot = rain(rho * np.interp(g, MM, Z)[:, None] + np.sqrt(1 - rho**2) * e)
    low = rng.random(U) < .4
    limit = log(80) + .4 * rng.normal(size=U) - .25 * low        # typical limit 80 mm/24 h, varies by road
    flood = 1 / (1 + np.exp(-(spot - limit) / slope))
    if null or attention: flood = flood[rng.permutation(D)]      # rain at the gauge made irrelevant
    w = flood.mean(1)**press                                     # press=0: storm size ignored
    if attention: w = np.exp(.75 * g)                            # newspapers follow the gauge, floods do not
    trend = 3.**((y - 2019.5) / 11)                              # three times the reporting in 2025 as in 2014
    busy = np.exp(.8 * rng.normal(size=U) - .32)
    for _ in range(8):
        share = np.exp(rng.uniform(log(.12), 0))                 # share of storms the press covers at all
        cover = (rng.random(D) < np.clip(share * w / w.mean(), 0, 1)) * np.exp(rng.normal(size=D) - .5)
        rate = np.exp(rng.uniform(log(.08), log(.9)))            # share of floods reported in a covered storm
        x = rng.random((D, U)) < flood * np.clip(rate * (cover * trend)[:, None] * busy, 0, .95)
        if ok(*counts(x, y)): return x, low, g, y

def counts(x, y):
    n = x.sum(0); s = x[:, n >= 3].any(1)                        # storms seen on the stretches that qualify
    return (n >= 3).sum(), (n >= 5).sum(), s.sum(), (s & np.isin(y, HELD)).sum(), x[:, n >= 3].sum()

def t_ok(d): return d.mean() / (d.std(ddof=1) / np.sqrt(len(d)) + 1e-9) > 1.67

def test(rng, x, low, g, y, shuffles=399):
    """Fit on odd years, score on even years. Rule = each road's own rate x one shared rain slope."""
    h = np.isin(y, HELD); f = ~h; n = x[f].sum(0); X = g - log(30)
    lst = np.flatnonzero(n > 0); un = np.flatnonzero(n == 0); al = np.r_[lst, rng.permutation(un)[:len(lst)]]
    day = x[f][:, lst].sum(1); b = 0.
    for _ in range(25):                                          # Poisson slope, lightly pulled to zero
        w = np.exp(b * X[f]); w /= w.sum(); m = w @ X[f]
        b += np.clip((day @ X[f] - day.sum() * m - .5 * b) / (day.sum() * (w @ (X[f] - m)**2) + .5), -1, 1)
    mult = np.minimum(np.exp(b * X[h]) / np.exp(b * X[f]).mean(), 50)
    rates = lambda i, k: (n[i] + k) / (k / (n[i].sum() / (f.sum() * len(i))) + f.sum())
    def ll(H, p): p = np.clip(p, 1e-5, .95); return H * np.log(p) + (1 - H) * np.log(1 - p)
    one = np.ones(h.sum())
    # baseline 1: same rate whatever the rain. Whole storm days are shuffled against the rain, inside each year
    H = x[h][:, lst]; a = rates(lst, 1.); gain = (ll(H, np.outer(mult, a)) - ll(H, np.outer(one, a))).sum()
    cnt, yy = H.sum(1), y[h]; real = b * (cnt @ X[h])            # days are already in year order
    perm = np.lexsort((rng.random((shuffles, len(yy))), np.broadcast_to(yy, (shuffles, len(yy)))), axis=1)
    win1 = gain > 0 and (1 + (b * (X[h][perm] @ cnt) >= real - 1e-9).sum()) / (shuffles + 1) <= .05
    # baseline 2: one rate for low ground, one for high; includes as many roads with no fit-year report
    H = x[h][:, al]; lo = low[al]; a = rates(al, .5)
    p2 = np.array([(n[al][lo == v].sum() + .5) / (max(1, (lo == v).sum()) * f.sum() + 1) for v in (0, 1)])[lo.astype(int)]
    G = ll(H, np.outer(mult, a)) - ll(H, np.outer(one, p2))
    win2 = t_ok(G.sum(1)) and t_ok(G.sum(0))                     # must hold with storms AND with stretches as the unit
    return win1, win2, win1 and win2

def corner(a):
    """Cities that only just meet the count: 30-45 stretches (3+), 15+ with 5+, storms within 1.25x of the line."""
    seed, storms, want, k = a; rng = np.random.default_rng(seed); r = []; rec = []
    ok = lambda s3, s5, s, h, q: 30 <= s3 <= 45 and s5 >= 15 and storms <= s <= 1.25 * storms and storms // 2 <= h <= .7 * storms
    for _ in range(4000):
        c = city(rng, ok, **k)
        if c: r.append(test(rng, *c)); rec.append(counts(c[0], c[3])[4])
        if len(r) >= want: break
    return np.array(r, float), np.array(rec)

tail = lambda n, k, p: sum(comb(n, i) * p**i * (1-p)**(n-i) for i in range(k, n + 1))
def power(n, p0, p1):
    k = next(k for k in range(n + 2) if tail(n, k, p0) <= .05); return tail(n, k, p1)

if __name__ == "__main__":
    print("1. RAIN DAYS HELD BACK (even years) / ALL")
    e = np.isin(YEARS, HELD)
    print("   " + "; ".join(f">={EDGE[j]} mm: {C[j][e].sum()}/{C[j].sum()}" for j in range(5)))
    print("2. ONE STRETCH, n storms: chance the next has less rain than the lowest seen | share of storms surely (95%) above it")
    print("   " + "; ".join(f"n={n}: {1/(n+1):.0%} | {.05**(1/n):.0%}" for n in (3, 5, 9, 14)))
    rng = np.random.default_rng(1)
    print("3. HOW LOOSELY THE GAUGE TELLS THE SPOT (assumed link)")
    for rho in (.8, .65, .5):
        s = np.exp(rain(rho * np.interp(log(40), MM, Z) + np.sqrt(1 - rho**2) * rng.normal(size=200000)))
        zg = rng.normal(size=2000000); sp = rain(rho * zg + np.sqrt(1 - rho**2) * rng.normal(size=2000000))
        fl = 1 / (1 + np.exp(-(sp - log(80)) / .25)); fl[sp < log(10)] = 0
        print(f"   link {rho}: gauge 40 mm -> spot middle half {np.quantile(s,.25):.0f}-{np.quantile(s,.75):.0f} mm, 1 in 20 above {np.quantile(s,.95):.0f} mm;"
              f" {fl[rain(zg) < log(10)].sum() / fl.sum():.0%} of floods on days under 10 mm at the gauge")
    print("4. CHANCE OF WINNING, cities that only just meet the count. Columns: beats 'as often as before' / beats 'low ground' / BOTH (cities)")
    G = dict(rho=.8, slope=.25); P = dict(rho=.65, slope=.25)
    S = [("fair gauge, press somewhat follows storm size", dict(G, press=.5)), ("fair gauge, press ignores storm size", dict(G, press=0.)),
         ("poor gauge, press somewhat follows storm size", dict(P, press=.5)), ("poor gauge, press ignores storm size", dict(P, press=0.))]
    S.append(("poor gauge, soft limits, press ignores size", dict(rho=.65, slope=.5, press=0.)))
    F = [("rain truly irrelevant", dict(G, press=0., null=True)), ("rain irrelevant, but press follows the gauge", dict(G, press=0., attention=True))]
    jobs = [(100 + i, st, 200, k) for st in (40, 60, 70) for i, (_, k) in enumerate(S)] + [(7, 70, 200, k) for _, k in F]
    with Pool() as pool: R = pool.map(corner, jobs, chunksize=1)
    for j, (r, q) in enumerate(R):
        nm = (S[j % 5] if j < 15 else F[j - 15])[0]
        if j < 15 and j % 5 == 0: print(f"   {jobs[j][1]} storms, {jobs[j][1]//2} held back")
        if j == 15: print("   FALSE WINS at 70 storms (first row should be about .05 / any / .05)")
        print(f"     {nm:46s} {r[:,0].mean():.2f} / {r[:,1].mean():.2f} / {r[:,2].mean():.2f}  ({len(r)}; median {np.median(q):.0f} stretch-storms)")
    print("5. LOW GROUND (stretch is the unit): power to show listed stretches lie in the lowest third more often than 1 in 3")
    for n in (20, 30, 50): print(f"   {n} stretches: true share 50%: {power(n,1/3,.5):.0%}; 55%: {power(n,1/3,.55):.0%}; 60%: {power(n,1/3,.6):.0%}; margin on any share +/-{.98/n**.5:.0%}")
    print("6. REPEATS BY LUCK: reports scattered over 550 roads, some more visible than others; roads reaching 2 / 3 storms (mean, 95th pct)")
    for N in (60, 100, 200, 300, 400):
        c = np.array([np.bincount(rng.choice(550, N, p=(w := rng.gamma(1, 1, 550)) / w.sum()), minlength=550) for _ in range(1000)])
        a, b = (c >= 2).sum(1), (c >= 3).sum(1); print(f"   {N} reports: 2+: {a.mean():.0f} ({np.quantile(a,.95):.0f}); 3+: {b.mean():.1f} ({np.quantile(b,.95):.0f})")
    print(f"seconds: {time.time()-T0:.0f}")
