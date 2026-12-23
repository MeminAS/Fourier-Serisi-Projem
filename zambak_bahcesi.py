"""Pınar'ın zambak bahçesi: harflerden kurulan piksel art animasyon.

Kurulum :  pip install pygame-ce numpy
Çalıştır:  python zambak_bahcesi.py

Çiçeklere tıkla: kapanıp açılır.   Boşluk: duraklat/oynat   R: baştan
S: harf/sayı   C: zambak rengi     Esc: çık
"""
import argparse
import math
import random

import numpy as np
import pygame

GEN, YUK, PANEL = 1120, 630, 92          # sahne ve altındaki kontrol paneli
AP = 2                                   # sahnenin bir pikseli, ekranda 2 piksel
W, H = GEN // AP, YUK // AP
UFUK = int(H * .6)
SON, KAPALI, HIZ = 14.0, 4.6, 1.25       # sap ve tomurcuk 4.6'ya kadar, sonrası açılma
AD = "PINAR"

PALET = {                                # kenar, ara, orta damar, benek/yazı
    "pembe": [(255, 240, 245), (247, 179, 208), (224, 122, 172), (176, 82, 127)],
    "beyaz": [(255, 250, 244), (255, 240, 238), (248, 205, 216), (208, 138, 166)],
    "leylak": [(246, 238, 255), (211, 180, 238), (166, 127, 210), (122, 85, 166)],
}
RENKLER = ["Karışık", "Pembe", "Beyaz"]
# x (-1..1), baş yüksekliği, büyüklük, gecikme, yana bakış, renk, tomurcuk yönü
ZAMBAKLAR = [
    (-.88, .735, .74, 1.6, .42, "leylak", 1), (.90, .725, .76, 2.0, -.45, "pembe", -1),
    (-.30, .700, .72, 2.4, .10, "leylak", -1), (.33, .690, .72, 1.2, -.12, "beyaz", 1),
    (-.60, .715, .86, .9, .38, "beyaz", -1), (.62, .705, .88, 1.5, -.38, "leylak", 1),
    (.00, .640, 1.05, 0, .06, "pembe", 1),
    (-.36, .865, .76, 2.3, .22, "pembe", -1), (.38, .875, .76, 3.0, -.24, "beyaz", 1),
]


def yumusak(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def yum(x, a, b):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def kar(p, q, t):
    return tuple(max(0, min(255, a + (b - a) * t)) for a, b in zip(p, q))


def egri(a, b, c, n=12):
    """İkinci dereceden Bézier eğrisinin noktaları."""
    return [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t * t * c[0],
             (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t * t * c[1]) for t in (i / n for i in range(n + 1))]


def saydam(g, y):
    return pygame.Surface((g, y), pygame.SRCALPHA)


def boya(yuzey, noktalar, renkler, dikey=False):
    """Çokgeni renk geçişiyle doldurur. renkler: [(konum 0-1, renk), ...]"""
    xs, ys = [p[0] for p in noktalar], [p[1] for p in noktalar]
    x0, y0 = math.floor(min(xs)), math.floor(min(ys))
    g, y = max(1, math.ceil(max(xs)) - x0 + 1), max(1, math.ceil(max(ys)) - y0 + 1)
    s = saydam(g, y)
    pygame.draw.polygon(s, (255, 255, 255, 255), [(a - x0, b - y0) for a, b in noktalar])
    n = y if dikey else g
    u = np.linspace(0, 1, n)
    c = np.stack([np.interp(u, [k for k, _ in renkler], [r[i] for _, r in renkler]) for i in range(3)], -1)
    px = pygame.surfarray.pixels3d(s)
    px[:] = c[None, :, :] if dikey else c[:, None, :]
    del px
    yuzey.blit(s, (x0, y0))


# ---------------------------------------------------------------- Harfler
class Yazi:
    """Harf resimlerini boy, renk ve açıya göre bir kez üretip saklar."""

    def __init__(self):
        self.font, self.resim = {}, {}

    def al(self, harf, boy, renk, aci=0):
        renk = tuple(int(k) // 8 * 8 for k in renk)
        aci = round(aci / 6) * 6 % 360
        k = (harf, boy, renk, aci)
        if k not in self.resim:
            if len(self.resim) > 30000:
                self.resim.clear()
            if boy not in self.font:
                self.font[boy] = pygame.font.SysFont("menlo,consolas,dejavusansmono,couriernew", boy, bold=True)
            r = self.font[boy].render(harf, True, renk)
            self.resim[k] = pygame.transform.rotozoom(r, aci, 1) if aci else r
        return self.resim[k]

    def bas(self, yuzey, harf, x, y, boy, renk, aci=0, alfa=255):
        r = self.al(harf, boy, renk, aci)
        r.set_alpha(int(alfa))
        yuzey.blit(r, (x - r.get_width() / 2, y - r.get_height() / 2))


# ---------------------------------------------------------------- Zambak (3B)
def omurga(t, o, tur):
    """Yaprağın yan kesiti: merkezden uzaklık ve yükseklik."""
    x, y, d = np.full_like(t, .03), np.zeros_like(t), t / 10
    for i in range(10):
        k = (i + .5) * d
        if tur < 2:
            oo = yumusak(o * 1.35 - (1 - k) * .35, 0, 1)
            th = (.30 - .62 * k) * (1 - oo) + (.20 + .55 * k + 1.55 * k * k) * oo
        else:
            th = o * (.10 + .62 * k)
        x, y = x + np.sin(th) * d, y + np.cos(th) * d
    return x, y


def yaprak(t, s, phi, tur, o):
    x, y = omurga(t, o, tur)
    x = x * (1.08 if tur else .97)
    en = (.135 if tur else .205) * 2.42 * (t + .004) ** .55 * np.maximum(1.004 - t, 0) ** .72 + .03 * (1 - t) ** 4
    u = s * en / x
    al = u / np.sqrt(1 + u * u * (.75 + (.12 - .75) * o))
    dalga = o * (.022 * np.sin(t * 15 + phi * 5 + s * 1.5) * s * s * t * 1.6 + .035 * s * s * (1 - t)
                 - .012 * np.exp(-s * s * 30) * t)
    return np.stack([x * np.cos(phi + al), x * np.sin(phi + al), y + dalga], -1)


def donus(egim, bak, yat):
    ct, st, cy, sy, cr, sr = math.cos(egim), math.sin(egim), math.cos(bak), math.sin(bak), math.cos(yat), math.sin(yat)

    def f(v):
        a = (v[0], v[2], -v[1])
        b = (a[0], a[1] * ct - a[2] * st, a[1] * st + a[2] * ct)
        d = (b[0] * cy + b[2] * sy, b[1], -b[0] * sy + b[2] * cy)
        return (d[0] * cr + d[1] * sr, -d[0] * sr + d[1] * cr, d[2])
    return np.array([f(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))])   # satır vektörü @ M


def zambak_resmi(yazi, L, o, olgun, bak, yat, don, renkler, stil, yazili=True):
    """Bir zambağı ekran boyutunda çizer; (resim, merkez) döndürür."""
    M = donus(.25 + .83 * yum(o, 0, .7), bak * (.3 + .7 * o), yat)
    l = L / AP                             # sahne pikseli cinsinden yaprak boyu
    boyut = int(l * 2.7) + 6
    orta = boyut / 2
    c1, c2, c3, c4 = (np.array(c) / 255 for c in renkler)
    nt, ns = int(l * 1.25) + 14, int(l * .5) + 12
    T, Sx = np.meshgrid(np.linspace(.004, .996, nt), np.linspace(-1, 1, ns), indexing="ij")
    noktalar, renk, harfler = [], [], []

    def ekrana(p):
        k = (1 + .16 * p[..., 2]) * l
        return orta + p[..., 0] * k, orta - p[..., 1] * k

    for q in range(6):
        tur, phi = q % 2, q * math.pi / 3 + don
        P = yaprak(T, Sx, phi, tur, o) @ M
        N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
        N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9
        ic = N[..., 2:3] > 0
        N = np.where(ic, N, -N)
        t, s = T[..., None], np.abs(Sx)[..., None]
        r = c3 + (c2 - c3) * yumusak(s + .12 * t, .02, .42)
        r = r + (c1 - r) * yumusak(s + .18 * yumusak(t, .75, 1), .5, .97)
        r = r * (1 - .035 * (.5 + .5 * np.cos(Sx[..., None] * 34)) * (1 - t * .5))
        bogaz = np.array([.72, .80, .40])
        on = bogaz + (r - bogaz) * yumusak(t, .04, .26)
        damar = np.array([.62, .74, .42])
        arka = r + (c1 - r) * .35
        arka = arka + (damar - arka) * .55 * np.exp(-s * s * 26) * (1 - t * .6)
        r = np.where(ic, on, arka)
        ny = .5 + .5 * N[..., 1:2]
        ham = np.array([.36, .74, .22]) * (1 - ny) + np.array([.62, .98, .38]) * ny
        genc = ham + (r - ham) * (.02 + .26 * t * t)
        r = genc + (r - genc) * olgun
        isik = np.array([.63, .53, .67]) + np.array([.58, .56, .50]) * np.maximum(0, N @ np.array([-.46, .63, .63]))[..., None]
        kenar = np.maximum(0, 1 - N[..., 2:3]) ** 2.6 * .22 * (.6 + .4 * N[..., 1:2])
        r = r * isik * (.94 + .16 * P[..., 2:3]) + np.array([1, .62, .52]) * kenar
        noktalar.append(P.reshape(-1, 3))
        renk.append(r.reshape(-1, 3))
        # Sözcükler dipten uca, yaprağın kıvrımı boyunca dizilir
        if yazili and o > .12:
            say = max(12, min(18, round(L / 10)))
            for j, sj in enumerate((-.6, 0, .6)):
                i = np.arange(int(say * .4), int(say * (.95 if j == 1 else .82)))
                tt = (i + .5) / say
                p0, p1 = yaprak(tt, sj, phi, tur, o) @ M, yaprak(np.minimum(tt + .03, .99), sj, phi, tur, o) @ M
                (x0, y0), (x1, y1) = ekrana(p0), ekrana(p1)
                harfler += [(int(k) + j * 2, a, b, z, math.degrees(math.atan2(-(d - b), c - a)))
                            for k, a, b, z, c, d in zip(i, x0, y0, p0[:, 2], x1, y1)]
    # Erkek organlar ve dişi organ
    for q in range(7):
        disi = q == 6
        phi = q * math.pi / 3 + .26 + don
        boy = (.74 if disi else .60) * (.45 + .55 * o)
        t = np.linspace(0, 1, int(l) + 6)
        x, y = omurga(t, o * (.2 if disi else 1), 2)
        yon = np.array([math.cos(phi), math.sin(phi), 0])
        P = np.outer(x * boy, yon) + np.outer(y * boy, [0, 0, 1])
        a, b = np.array([.70, .80, .45]), np.array([.93, .88, .76])
        noktalar.append(P @ M + [0, 0, .012 * yum(o, .4, .65)])
        renk.append(a + (b - a) * t[:, None])
        if o > .3:                         # başçık: uçta enine duran küçük elips
            u, v = np.random.default_rng(q).normal(size=(2, 260))
            n = np.maximum(1, np.hypot(u, v))
            en = np.array([-math.sin(phi), math.cos(phi), 0])
            by, kx = np.array([.03, .03] if disi else [.075, .02]) * (.4 + .6 * yum(o, .3, .6))
            B = P[-1] + np.outer(u / n * by, en) + np.outer(v / n * kx, yon)
            noktalar.append(B @ M + [0, 0, .04 * yum(o, .4, .65)])
            c = np.array([.60, .32, .50]) if disi else np.array([.86, .40, .16])
            renk.append(np.tile(c, (260, 1)) * (1 + .12 * (v / n))[:, None])
    P, C = np.concatenate(noktalar), np.concatenate(renk)
    x, y = ekrana(P)
    x, y = np.round(x).astype(int), np.round(y).astype(int)
    tut = (x > 1) & (x < boyut - 3) & (y > 1) & (y < boyut - 3)
    sira = np.argsort(P[tut, 2], kind="stable")
    x, y, z, C = x[tut][sira], y[tut][sira], P[tut, 2][sira], np.clip(C[tut][sira], 0, 1)
    renkli, dolu, derin = np.zeros((boyut, boyut, 3)), np.zeros((boyut, boyut), bool), np.full((boyut, boyut), -9.0)
    for dx, dy in ((1, 0), (0, 1), (0, 0)):   # arkadan öne; önde olan üste yazar
        yeni = z >= derin[x + dx, y + dy] - .02
        a, b = x[yeni] + dx, y[yeni] + dy
        renkli[a, b], dolu[a, b], derin[a, b] = C[yeni], True, z[yeni]
    cevre = np.zeros_like(dolu)
    cevre[1:] |= dolu[:-1]; cevre[:-1] |= dolu[1:]; cevre[:, 1:] |= dolu[:, :-1]; cevre[:, :-1] |= dolu[:, 1:]
    cevre &= ~dolu
    renkli[cevre] = (.33, .19, .37)
    kucuk = saydam(boyut, boyut)
    pygame.surfarray.pixels3d(kucuk)[:] = (renkli * 255).astype(np.uint8)
    pygame.surfarray.pixels_alpha(kucuk)[:] = np.where(dolu | cevre, 255, 0)
    resim = pygame.transform.scale(kucuk, (boyut * AP, boyut * AP))
    punto = max(8, round(L * .083))
    gor = yum(o, .12, .55)
    for i, a, b, zz, aci in harfler:
        xi, yi = int(a), int(b)
        if not (0 < xi < boyut - 1 and 0 < yi < boyut - 1) or not dolu[xi, yi] or derin[xi, yi] > zz + .05:
            continue                       # önünde başka yaprak var
        r = renkli[xi, yi]
        parlak = r @ [.3, .55, .15]
        hedef = np.array(c4) if parlak > .66 else np.array([1, .96, .98])
        r = r + (hedef - r) * (.58 if parlak > .66 else .42)
        yazi.bas(resim, isaret(stil, i), a * AP, b * AP, punto, r * 255, aci, 225 * gor)
    return resim, orta * AP


def isaret(stil, i):
    return AD[i % len(AD)] if stil == "Harf" else str(1 + (i * 7 + (i * i >> 3)) % 9)


# ---------------------------------------------------------------- Manzara
class Manzara:
    """Dağlar, şatolar ve çimenlik: bir kez çizilir."""
    PUS = (232, 140, 184)

    def __init__(self):
        self.s, self.pencere, self.r = saydam(W, H), [], random.Random(8)
        self.dag(H * .17, (176, 143, 196), (230, 176, 196), 5)
        self.dag(H * .10, (150, 122, 180), (205, 160, 194), 11)
        k = min(W * .072, H * .052)
        self.kucuk_sato(W * .13, UFUK - H * .035, k * .62, .16)
        self.kucuk_sato(W * .95, UFUK - H * .04, k * .46, .24)
        self.buyuk_sato(W * .69, UFUK - k * .3, k, .06)
        self.bina = pygame.surfarray.array_alpha(self.s) > 250
        self.cimen()

    def tepe(self, x, n):
        return UFUK + H * (.012, .075, .19)[n] - H * (.022, .035, .04)[n] * math.sin(x / W * (4.2, 3.4, 2.9)[n] + (.4, 2.7, .5)[n])

    def renk(self, c, s):
        return kar(c, self.PUS, s)

    def dag(self, yuk, a, b, tohum):
        r = random.Random(tohum)
        f = [r.random() * 6 for _ in range(3)]
        n = [(x, UFUK - yuk * max(0, .5 + .28 * math.sin(x / W * 7.7 + f[0]) + .16 * math.sin(x / W * 19 + f[1])))
             for x in range(0, W + 4, 3)]
        boya(self.s, n + [(W, H), (0, H)], [(0, a), (.5, b), (1, b)], True)

    def kule(self, x, y, w, h, cati, s, bayrak=False, mazgal=False):
        c = self.renk
        tas = [(0, c((159, 122, 173), s)), (.3, c((118, 87, 154), s)), (1, c((88, 66, 130), s))]
        boya(self.s, [(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)], tas)
        b, bh = w * 1.28, min(w * .5, h * .2)
        t = y - h - bh
        boya(self.s, [(x - w / 2, y - h + bh * .5), (x - b / 2, y - h), (x - b / 2, t), (x + b / 2, t), (x + b / 2, y - h), (x + w / 2, y - h + bh * .5)], tas)
        pygame.draw.line(self.s, c((88, 66, 130), s), (x - b / 2, y - h), (x + b / 2, y - h))
        if mazgal:
            for i in range(4):
                pygame.draw.rect(self.s, c((118, 87, 154), s), (x - b / 2 + b * i / 3.6, t - 2, max(1, b / 8), 2))
        if cati:
            q = b * .62
            sol = egri((x - q, t + 1), (x - q * .36, t - cati * .3), (x, t - cati), 8)
            boya(self.s, sol + [(2 * x - a, d) for a, d in reversed(sol)],
                 [(0, c((160, 116, 156), s)), (.38, c((108, 82, 150), s)), (.62, c((70, 53, 111), s)), (1, c((70, 53, 111), s))])
            pygame.draw.line(self.s, c((70, 53, 111), s), (x, t - cati), (x, t - cati - w * .42))
            if bayrak:
                pygame.draw.polygon(self.s, c((255, 111, 159), s * .6), [(x, t - cati - w * .5), (x + max(5, w * .62), t - cati - w * .28), (x, t - cati - w * .1)])
        sira = max(1, int(h / (w * 1.15)))
        for i in range(sira):
            for d in ((-.2, .2) if w > 11 else (0,)):
                if self.r.random() < .74:
                    self.pencere.append((x + d * w, y - h + bh * .7 + (i + .35) * (h - bh) / (sira + .4), max(1, round(w * .12)), max(2, round(w * .27)), self.r.random(), s))
        if w > 7:
            for d in (-.3, 0, .3):
                self.pencere.append((x + d * w, t + bh * .28, max(1, round(w * .1)), max(2, round(bh * .5)), self.r.random(), s))

    def salon(self, x0, x1, y, h, cati, k, s):
        c, en = self.renk, x1 - x0
        boya(self.s, [(x0, y), (x0, y - h), (x1, y - h), (x1, y)], [(0, c((148, 112, 159), s)), (1, c((101, 78, 146), s))])
        if cati:
            boya(self.s, [(x0 - en * .03, y - h), (x0 + en * .09, y - h - cati), (x1 - en * .09, y - h - cati), (x1 + en * .03, y - h)],
                 [(0, c((130, 92, 141), s)), (1, c((77, 59, 120), s))], True)
        else:
            x = x0
            while x < x1 - 1:
                pygame.draw.rect(self.s, c((125, 95, 152), s), (x, y - h - k * .16, max(1, k * .19), max(1, k * .18) + 1))
                x += k * .36
        n = max(2, round(en / (k * .55)))
        for i in range(n):
            self.pencere.append((x0 + en * (i + .5) / n, y - h * .8, max(1, round(k * .17)), max(2, round(h * .42)), self.r.random() * .6, s))

    def kaya(self, x, y, k, s, en, yuk):
        n = []
        for i in range(23):
            u = i / 11 - 1
            t = yum(1 - abs(u), 0, .3)
            n.append((x + u * en * 1.2 * k, y + k * (1.6 - t * (1.6 + yuk)) + (self.r.random() - .5) * k * .35 * (1.2 - t)))
        boya(self.s, [(x - en * 1.35 * k, y + k * 3)] + n + [(x + en * 1.35 * k, y + k * 3)],
             [(0, self.renk((156, 99, 145), s)), (.45, self.renk((85, 56, 104), s)), (1, self.renk((56, 36, 79), s))])

    def buyuk_sato(self, x, y, k, s):
        ku = lambda a, w, h, t, b=.5, f=False: self.kule(x + a * k, y - b * k, w * k, h * k, t * k, s, f)
        # kemerli köprü
        x0, x1 = x - 9.2 * k, x - 3.6 * k
        pygame.draw.rect(self.s, self.renk((120, 78, 128), s), (x0, y - k * .87, x1 - x0, k * 3))
        for i in range(7):
            a = x0 + (x1 - x0) * (i + .5) / 7
            pygame.draw.rect(self.s, self.renk((205, 160, 194), .1), (a - k * .28, y, k * .56, k * 2.2), border_top_left_radius=int(k * .28), border_top_right_radius=int(k * .28))
        ku(-2.5, .7, 4.3, 1.8); ku(2.4, .85, 4.9, 2.1, .5, True); ku(.55, 1.3, 5.7, 2.9, .5, True); ku(-.75, .75, 4.9, 2.0)
        self.kaya(x, y, k, s, 4.9, .75)
        self.salon(x + .1 * k, x + 3.4 * k, y - .4 * k, 3.1 * k, 0, k, s)
        self.salon(x - 3.9 * k, x - .7 * k, y - .4 * k, 2.1 * k, 1.35 * k, k, s)
        ku(1.75, .5, 4.1, 1.5); ku(-1.85, .42, 3.7, 1.35)
        ku(-.35, 1.05, 3.5, 1.9, .3, True); ku(3.35, 1.1, 3.3, 2.0, .3); ku(-4.0, .95, 2.8, 1.75, .3, True)
        ku(2.35, .62, 2.3, 1.15, .1); ku(4.35, .7, 1.8, 1.2, .1); ku(-2.7, .55, 1.6, .95, .1)
        self.salon(x - 3.6 * k, x + 4.1 * k, y, .85 * k, 0, k, s)

    def kucuk_sato(self, x, y, k, s):
        ku = lambda a, w, h, t, b=.4, **e: self.kule(x + a * k, y - b * k, w * k, h * k, t * k, s, **e)
        ku(.2, 1.2, 5.2, 2.7, bayrak=True); ku(-1.3, .8, 4.0, 1.9)
        self.kaya(x, y, k, s, 3.4, .7)
        self.salon(x - 2.2 * k, x + 2.2 * k, y - .3 * k, 2.2 * k, 0, k, s)
        ku(1.5, .7, 3.7, 1.7); ku(-2.3, .95, 2.9, 0, .3, mazgal=True); ku(2.4, .95, 2.6, 1.6, .3); ku(-.5, .8, 2.7, 1.5, .2)

    def cimen(self):
        r = random.Random(77)
        katlar = [((169, 189, 152), (134, 168, 138)), ((139, 174, 136), (106, 145, 122)), ((116, 159, 124), (56, 92, 86))]
        for n, (a, b) in enumerate(katlar):
            sirt = [(x, self.tepe(x, n)) for x in range(0, W + 4, 4)]
            boya(self.s, sirt + [(W, H), (0, H)], [(0, a), (.45 if n < 2 else 1, b), (1, b)], True)
            pygame.draw.lines(self.s, kar(a, (255, 196, 190), .45), False, sirt)
            if n == 2:
                break
            for _ in range(9):               # uzaktaki ağaç kümeleri
                bx, bb = r.random() * W, H * (.02 if n else .012)
                for j in range(r.randint(3, 6)):
                    x = bx + (j - 2) * bb * .8
                    y, h = self.tepe(x, n) + 1, bb * (1.6 + r.random() * 1.5)
                    pygame.draw.polygon(self.s, (40, 82, 72) if n else (98, 104, 118), [(x - h * .24, y), (x, y - h), (x + h * .24, y)])
        for d in sorted(r.random() ** .8 for _ in range(3000)):
            x = r.random() * W
            y = self.tepe(x, 0) + 2 + d * (H * 1.03 - self.tepe(x, 0))
            h = (2 + 15 * d * d) * (.6 + r.random() * .7)
            renk = kar(kar((118, 160, 110), (52, 104, 76), d), r.choice([(168, 206, 122), (40, 76, 68), (150, 190, 120)]), r.random() * .4)
            u = (x + (r.random() - .5) * h * .8, y - h)
            pygame.draw.line(self.s, renk, (x, y), u)
            if r.random() < .03:             # minik kır çiçekleri
                q, (a, b) = r.choice([(255, 217, 236), (230, 184, 255), (255, 243, 214)]), (int(u[0]), int(u[1]))
                for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    self.s.fill(q, (a + i, b + j, 1, 1))
                self.s.fill((255, 207, 92), (a, b, 1, 1))


# ---------------------------------------------------------------- Uygulama
class Bahce:
    def __init__(self, ekran):
        self.ekran, self.yazi = ekran, Yazi()
        self.m = Manzara()
        self.z, self.yon, self.zaman, self.oynuyor = 0.0, 1, 0.0, True
        self.stil, self.renk = "Harf", "Karışık"
        self.sahne, self.bitki = pygame.Surface((W, H)), saydam(W, H)
        self.tuval = pygame.Surface((GEN, YUK))
        r = random.Random(41)
        self.yildiz = [(r.random() * W, r.random() * UFUK * .62, r.random() * 6.3) for _ in range(55)]
        self.bocek = [(r.random(), r.random(), r.random(), r.randint(4, 8)) for _ in range(16)]
        self.bulut = [(b, y, boy, h, self.bulut_yap(t, boy)) for b, y, boy, h, t in
                      ((.05, .06, 1.1, 1.1, 3), (.42, .2, .8, .7, 14), (.7, .02, .95, .9, 29), (.25, .42, .7, .5, 29), (.88, .36, .85, .8, 3))]
        self.otlar = [(i * 3 + r.random() * 3, H * (.035 + .085 * r.random() ** 1.6), r.random() - .5, r.random() * 1.4,
                       kar((62, 100, 88), (214, 140, 150) if r.random() < .12 else (104, 168, 98), r.random() * .75)) for i in range(W // 3)]
        self.isik = {b: self.parilti(b) for b in range(4, 9)}
        self.gunes_hale = self.parilti(int(H * .5), (255, 150, 130), .42)
        X, Y = np.meshgrid(np.arange(W) / W, np.arange(H) / H, indexing="ij")
        self.gec = self.gecikme(X, Y, np)
        self.cache, self.kare, self.bekleyen, self.sira = {}, 0, [], set()
        self.buyuk = pygame.font.SysFont("avenirnext,segoeui,dejavusans,arial", 19)
        self.yazilari_diz()

    @staticmethod
    def gecikme(x, y, m=math):
        return .24 + .22 * m.sin(x * 9 + 2 * m.sin(y * 7)) + .3 * (1 - y)

    @staticmethod
    def parilti(b, renk=(255, 226, 140), guc=.9):
        s = pygame.Surface((2 * b, 2 * b))
        X, Y = np.meshgrid(np.arange(2 * b) - b + .5, np.arange(2 * b) - b + .5, indexing="ij")
        a = np.maximum(0, 1 - np.hypot(X, Y) / b) ** 2.4 * guc
        pygame.surfarray.pixels3d(s)[:] = a[..., None] * renk
        return s

    @staticmethod
    def bulut_yap(tohum, boy):
        r = np.random.default_rng(tohum)
        g = int(boy * W * .42)
        y = int(g * .3)
        X, Y = np.meshgrid(np.linspace(0, 420, g), np.linspace(0, 130, y), indexing="ij")
        c, a = np.zeros((g, y, 3)), np.zeros((g, y))
        for renk, dy, guc in (((255, 176, 178), 9, .34), ((214, 122, 190), 0, .3), ((150, 92, 184), -8, .22)):
            for _ in range(34):
                u = r.uniform(-1, 1)
                b = r.uniform(16, 42) * (1.1 - abs(u) * .6)
                d = np.maximum(0, 1 - np.hypot((X - 210 - u * 150) / 1.9, (Y - 68 - dy - r.uniform(-13, 13) * (1 - u * u)) / .62) / b) * guc
                c = c * (1 - d[..., None]) + np.array(renk) * d[..., None]
                a = a * (1 - d) + d
        s = saydam(g, y)
        pygame.surfarray.pixels3d(s)[:] = np.clip(c / np.maximum(a, .01)[..., None], 0, 255)
        pygame.surfarray.pixels_alpha(s)[:] = a * 255
        return s

    def yazilari_diz(self):
        """Yazıların yeri: şato duvarlarına satırlar, çimene tepeleri izleyen sözcükler."""
        r, m = random.Random(9), self.m
        px = pygame.surfarray.array3d(m.s).astype(int)
        dolu = np.zeros((W, H), bool)
        for x, y, w, h, *_ in m.pencere:
            dolu[max(0, int(x - w / 2 - 1)):int(x + w / 2 + 2), max(0, int(y - 1)):int(y + h + 1)] = True
        self.harfler = []

        def ekle(x, y, boy, i, kal, aci=0.0):
            c = px[min(W - 1, max(0, int(x / AP))), min(H - 1, max(0, int(y / AP)))]
            self.harfler.append((x, y, boy, isaret(self.stil, i), kal, aci, kar(c, (255, 237, 230), .5),
                                 self.gecikme(x / GEN, y / YUK) + r.random() * .12, r.random() * GEN, r.random() * YUK, r.random() - .5))
        for j, y in enumerate(range(8, UFUK * AP, 24)):          # gökyüzünü kurup eriyen harfler
            for i, x in enumerate(range(0, GEN, 22)):
                x2, y2 = x + r.uniform(-6, 6), y + r.uniform(-6, 6)
                ekle(x2, y2, r.choice((11, 13, 15)), i + j * 2, 0)
        for j, y in enumerate(range(8, int((UFUK + H * .03) * AP), 10)):
            for i, x in enumerate(range(4, GEN - 4, 7)):
                a, b = x // AP, y // AP
                if y < m.tepe(a, 0) * AP - 6 and m.bina[a, b]:
                    k = np.s_[max(0, a - 2):a + 3, max(0, b - 3):b + 4]
                    if m.bina[k].all() and not dolu[k].any() and np.ptp(px[k].sum(-1)) < 75:
                        ekle(x, y, 10, i + j * 2, 105)
        d = .03
        while d < 1.03:
            boy = int(10 + 11 * d)

            def Y(x):
                t = (m.tepe(x / AP, 0) * (1 - d) + m.tepe(x / AP, 2) * d) * AP
                return t + boy + d * (YUK - t) * .97
            x = -r.random() * 60
            while x < GEN:
                for i in range(5):
                    ekle(x, Y(x), boy, i, 100, -math.degrees(math.atan2(Y(x + 4) - Y(x - 4), 8)))
                    x += boy * .66
                x += boy * r.uniform(2, 8)
            d += .035 + d * .055
        self.duragan = saydam(GEN, YUK)          # yerine oturmuş yazılar tek resimde
        for x, y, boy, h, kal, aci, c, *_ in self.harfler:
            if kal:
                self.yazi.bas(self.duragan, h, x, y, boy, c, aci, kal)

    # ---- her karede
    def gokyuzu(self, p):
        s, z = self.sahne, self.zaman
        a = [(119, 99, 174), (156, 120, 190), (199, 145, 196), (232, 166, 192), (248, 198, 187)]
        b = [(92, 77, 152), (130, 101, 174), (176, 124, 186), (218, 148, 186), (239, 173, 184)]
        u = np.linspace(0, 1, UFUK + 12)
        satir = np.stack([np.interp(u, (0, .26, .55, .8, 1), [k[i] + (q[i] - k[i]) * p for k, q in zip(a, b)]) for i in range(3)], -1)
        px = pygame.surfarray.pixels3d(s)
        px[:, :UFUK + 12] = satir[None]
        del px
        for x, y, f in self.yildiz:
            k = (.3 + .7 * (.5 + .5 * math.sin(z * .6 + f))) * (.3 + .7 * p) * (1 - y / UFUK * 1.4)
            if k > .08:
                q = kar(satir[int(y)], (255, 240, 250), k)
                s.fill(q, (int(x) - 1, int(y), 3, 1)); s.fill(q, (int(x), int(y) - 1, 1, 3))
        r, gx, gy = H * .085, W * .37, UFUK - H * (.27 - .17 * p)
        isin = saydam(W, UFUK + 12)
        for i in range(14):
            t = z * .03 + i * math.pi / 7
            for n in range(5, 0, -1):          # uca doğru sönen ışın
                L = r * (1 + n * (.72 + .1 * math.sin(i * 2.4 + z * .5)))
                k = .1 + .32 * n / 5
                yan = (-math.sin(t) * r * k, math.cos(t) * r * k)
                uc = (gx + math.cos(t) * L, gy + math.sin(t) * L)
                pygame.draw.polygon(isin, (255, 224, 205, 44 - n * 7), [(gx, gy), (uc[0] + yan[0], uc[1] + yan[1]), (uc[0] - yan[0], uc[1] - yan[1])])
        s.blit(isin, (0, 0))
        h = self.gunes_hale
        s.blit(h, (gx - h.get_width() / 2, gy - h.get_height() / 2), special_flags=pygame.BLEND_RGB_ADD)
        pygame.draw.circle(s, (255, 230, 190), (gx, gy), r)
        pygame.draw.circle(s, (255, 238, 204), (gx, gy - 1), r - 2)
        for bas, y, boy, hiz, resim in self.bulut:
            en = resim.get_width()
            s.blit(resim, ((bas * (W + en) + z * hiz * 2.5) % (W + en) - en, y * UFUK))

    def baykus(self, t):
        u = (t % 26) / 15
        if u > 1:
            return
        s, x, y, b, k = self.sahne, W * (1.1 - 1.2 * u), UFUK * (.34 + .1 * math.sin(u * 7)), H * .026, math.sin(t * 7.5)
        c = (58, 34, 86)
        for q in (-1, 1):
            pygame.draw.polygon(s, c, [(x, y - b * .3), (x + q * b * 1.1, y - b * (.4 + .9 * k)), (x + q * b * 2.3, y - b * (.1 + 1.2 * k)), (x, y + b * .4)])
            pygame.draw.polygon(s, c, [(x + q * b * .45, y - b * .5), (x + q * b * .36, y - b * 1.2), (x, y - b * .8)])
        pygame.draw.ellipse(s, c, (x - b * .5, y - b * .8, b, b * 1.5))
        for q in (-1, 1):
            s.fill((255, 217, 138), (int(x + q * b * .2), int(y - b * .55), 1, 1))
        pygame.draw.rect(s, (255, 240, 220), (x - b * .4, y + b * .75, b * .85, b * .55))
        s.fill((212, 60, 108), (int(x), int(y + b), 1, 1))

    def sap(self, n, kal):
        nokta = egri(*n, 16)
        for en, c, kay in ((1, (90, 138, 104), 0), (.55, (127, 176, 126), -.2), (.2, (184, 216, 160), -.3)):
            g = max(1, round(kal * en))
            for a, b in zip(nokta, nokta[1:]):
                pygame.draw.line(self.bitki, c, (a[0] + kay * kal, a[1]), (b[0] + kay * kal, b[1]), g)

    def yesil(self, x, y, aci, boy, en, isik):
        if boy < 2:
            return
        s, k = math.sin(aci), -math.cos(aci)
        sark = boy * .22 * abs(s)
        uc, o = (x + s * boy, y + k * boy + sark), (x + s * boy * .45, y + k * boy * .5 - sark * .25)
        nx, ny = -k * en, s * en
        n = egri((x, y), (o[0] + nx, o[1] + ny), uc, 8) + egri(uc, (o[0] - nx, o[1] - ny), (x, y), 8)
        pygame.draw.polygon(self.bitki, kar((92, 140, 100), (140, 184, 124), isik), n)
        pygame.draw.lines(self.bitki, kar((130, 172, 116), (190, 220, 156), isik), False, egri((x, y), o, uc, 8))

    def zambak(self, no, L, o, olgun, bak, yat, don, renk, yazili):
        """Çiçek resmi yalnızca görünüşü değişince yeniden çizilir."""
        k = (round(L / 3), round(o * 60), round(olgun * 12), renk, self.stil)
        eski = self.cache.get(no)
        if eski and eski[0] != k:              # kare başına birkaç çiçek yenilenir, sırayla
            hemen = not self.oynuyor or eski[0][3:] != k[3:]
            self.bekleyen.append((self.kare - eski[2], no))
            if not hemen and no not in self.sira:
                return eski[1]
        if not eski or eski[0] != k:
            self.cache[no] = (k, zambak_resmi(self.yazi, max(6, k[0] * 3), k[1] / 60, k[2] / 12, bak, yat, don, PALET[renk], self.stil, yazili), self.kare)
        return self.cache[no][1]

    def ciz(self):
        self.kare += 1
        self.sira = {no for _, no in sorted(self.bekleyen, reverse=True)[:3]}   # en çok bekleyenler
        self.bekleyen = []
        z, zaman, p = self.z, self.zaman, yum(self.z, 0, SON)
        self.gokyuzu(p)
        self.baykus(zaman + 21)
        self.sahne.blit(self.m.s, (0, 0))
        for x, y, w, h, f, uzak in self.m.pencere:    # akşam çöktükçe pencereler yanar
            a = yum(p, f * .62, f * .62 + .2) * (.94 + .06 * math.sin(zaman + f * 40)) * (1 - uzak)
            self.sahne.fill(kar((66, 46, 98), (255, 222, 150), a), (round(x - w / 2), round(y), w, h))
        t = self.tuval
        pygame.transform.scale(self.sahne, (GEN, YUK), t)
        kurul = z / 3.6 * 1.5
        if kurul >= 1.5:
            t.blit(self.duragan, (0, 0))

        self.bitki.fill((0, 0, 0, 0))
        cicekler, L0 = [], YUK * .285
        for no, (qx, qy, boy, gec, bak, renk, tom) in enumerate(ZAMBAKLAR):
            L, l = L0 * boy, L0 * boy / AP
            s, buyu = yum(z, gec * .3, 2.4 + gec * .4), yum(z, 1.2 + gec * .4, 4.4 + gec * .4)
            o = yum(z, KAPALI - .2 + gec, KAPALI + 6.3 + gec)
            if s < .01:
                continue
            es, yan = math.sin(zaman * .9 + no * 1.9) * .6 + math.sin(zaman * .47 + no) * .4, 1 if no % 2 else -1
            kx = W * (.5 + qx * .49)
            dip = (kx - yan * l * .12, H * 1.02)
            bas = (kx + es * l * .035, dip[1] + (H * qy - dip[1]) * s)
            n = (dip, (dip[0] + yan * l * .1, (dip[1] + bas[1]) / 2), (bas[0], bas[1] + l * .05))
            yol = egri(*n, 100)
            kal = max(2, l * .065)
            tx, ty = yol[74][0] + tom * l * .52 * buyu, yol[74][1] - l * .34 * buyu + es
            if buyu > .05:
                self.sap((yol[74], (yol[74][0] + tom * l * .42 * buyu, yol[74][1] - l * .02), (tx, ty)), kal * .6)
            self.sap(n, kal)
            for i in range(11):
                k = .12 + i * .078
                b = l * (.78 - .4 * k) * yum(s, k * .7, k * .7 + .4)
                self.yesil(*yol[int(k * 100)], (1 if i % 2 else -1) * (1.12 - .3 * k) + es * .05, b, b * .19, (.3 if i % 2 else .75) + .2 * k)
            if self.renk != "Karışık":
                renk = self.renk.lower()
            if buyu > .05:
                if buyu > .15:
                    cicekler.append((tx, ty, self.zambak(-1 - no, L * .5 * buyu, .03 + .1 * o, .12, tom * .5, tom * .3, no, renk, False)))
                cicekler.append((*bas, self.zambak(no, L * (.2 + .8 * buyu), o, yum(o + buyu * .12, .05, .42), bak, bak * -.18, no * 1.3 + .52, renk, True)))
        t.blit(pygame.transform.scale(self.bitki, (GEN, YUK)), (0, 0))
        for x, y, (resim, orta) in cicekler:
            t.blit(resim, (x * AP - orta, y * AP - orta))

        self.bitki.fill((0, 0, 0, 0))                  # öndeki otlar rüzgârda sallanır
        for x, h, e, f, c in self.otlar:
            u = x + e * h * .7 + math.sin(zaman * 1.3 + f + x * .024) * h * .13
            pygame.draw.polygon(self.bitki, c, [(x - 1, H), (x + (u - x) * .3 - .5, H - h * .55), (u, H - h), (x + 1.5, H)])
        t.blit(pygame.transform.scale(self.bitki, (GEN, YUK)), (0, 0))
        for x, y, f, b in self.bocek:
            a = max(0, math.sin(zaman * .7 + f * 9)) * yum(p, .25, .8)
            if a > .3:
                s = self.isik[max(4, round(b * a))]
                s = pygame.transform.scale(s, (s.get_width() * AP, s.get_height() * AP))
                t.blit(s, ((x + .025 * math.sin(zaman * .35 + f * 5)) * GEN, (UFUK + (y - .05 * math.sin(zaman * .5 + f * 3)) * (H - UFUK)) * AP), special_flags=pygame.BLEND_RGB_ADD)
        if kurul < 1.5:
            self.kurulus(kurul)
        self.ekran.blit(t, (0, 0))
        self.panel()

    def kurulus(self, kurul):
        """Dağınık harfler yerlerine uçar; kondukları yerde sahne belirir."""
        ort = saydam(W, H)
        ort.fill((29, 16, 51))
        pygame.surfarray.pixels_alpha(ort)[:] = (1 - yumusak(kurul, self.gec + .26, self.gec + .60)) * 255
        self.tuval.blit(pygame.transform.smoothscale(ort, (GEN, YUK)), (0, 0))
        for x, y, boy, h, kal, aci, c, d, bx, by, s in self.harfler:
            e = yum(kurul, d, d + .4)
            k = 1 - e
            alfa = 190 * (1 - yum(kurul, d + .34, d + .62))
            alfa = alfa if e < .7 else max(kal, alfa)
            if alfa < 6:
                continue
            X = bx + (x - bx) * e + math.sin(self.zaman * .5 + s * 40) * k * 14 + math.sin(e * math.pi) * s * 180
            Y = by + (y - by) * e + math.cos(self.zaman * .4 + s * 57) * k * 14
            self.yazi.bas(self.tuval, h, X, Y, boy, kar((230, 188, 235), c, round(e * 4) / 4), aci + round(k * s * 16) * 14, alfa)

    # ---- kontrol paneli
    def dugmeler(self):
        yeni = RENKLER[(RENKLER.index(self.renk) + 1) % 3]
        ad = ["Duraklat" if self.oynuyor else "Oynat", "Baştan", "Sayı" if self.stil == "Harf" else "Pınar", yeni]
        return [(a, pygame.Rect(GEN // 2 + 20 + i * 132, YUK + 24, 122, 44)) for i, a in enumerate(ad)]

    CUBUK = pygame.Rect(130, YUK + 43, 400, 6)

    def panel(self):
        e = self.ekran
        e.fill((29, 16, 51), (0, YUK, GEN, PANEL))
        yaz = lambda m, c, yer: e.blit(q := self.buyuk.render(m, True, c), q.get_rect(center=yer))
        yaz("Açılma", (255, 233, 244), (78, YUK + 46))
        x = self.CUBUK.x + self.CUBUK.w * self.z / SON
        pygame.draw.rect(e, (109, 84, 144), self.CUBUK, border_radius=3)
        pygame.draw.rect(e, (245, 138, 192), (self.CUBUK.x, self.CUBUK.y, x - self.CUBUK.x, 6), border_radius=3)
        pygame.draw.circle(e, (245, 138, 192), (x, self.CUBUK.centery), 10)
        for i, (ad, r) in enumerate(self.dugmeler()):
            ust = r.collidepoint(pygame.mouse.get_pos())
            pygame.draw.rect(e, (245, 138, 192) if i == 0 or ust else (109, 84, 144), r, 0 if i == 0 else 1, border_radius=22)
            yaz(ad, (44, 10, 43) if i == 0 else (255, 233, 244), r.center)

    def bas(self, i):
        if i == 0:
            self.oynuyor = not self.oynuyor
        elif i == 1:
            self.z, self.yon, self.oynuyor = 0.0, 1, True
        elif i == 2:
            self.stil = "Sayı" if self.stil == "Harf" else "Harf"
            self.yazilari_diz()
        else:
            self.renk = RENKLER[(RENKLER.index(self.renk) + 1) % 3]

    def cicege_dokun(self):
        self.yon = 1 if self.z <= KAPALI else -1 if self.z >= SON else -self.yon if self.oynuyor else self.yon
        self.oynuyor = True

    def ilerle(self, dt):
        if not self.oynuyor:
            return
        dt = min(.1, dt) * HIZ
        self.zaman += dt
        if self.yon > 0:
            self.z = min(SON, self.z + dt)
        elif self.z > KAPALI:                          # kapanış tomurcukta durur
            self.z = max(KAPALI, self.z - 2 * dt)


def calistir():
    ekran = pygame.display.set_mode((GEN, YUK + PANEL))
    pygame.display.set_caption("Şatonun zambakları")
    b, saat, surukle = Bahce(ekran), pygame.time.Clock(), False
    while True:
        dt = saat.tick(30) / 1000
        for o in pygame.event.get():
            if o.type == pygame.QUIT or o.type == pygame.KEYDOWN and o.key == pygame.K_ESCAPE:
                return
            if o.type == pygame.KEYDOWN and o.key in (pygame.K_SPACE, pygame.K_r, pygame.K_s, pygame.K_c):
                b.bas((pygame.K_SPACE, pygame.K_r, pygame.K_s, pygame.K_c).index(o.key))
            if o.type == pygame.MOUSEBUTTONDOWN and o.button == 1:
                if o.pos[1] < YUK:
                    b.cicege_dokun()
                elif b.CUBUK.inflate(30, 40).collidepoint(o.pos):
                    surukle = True
                for i, (_, r) in enumerate(b.dugmeler()):
                    if r.collidepoint(o.pos):
                        b.bas(i)
            if o.type == pygame.MOUSEBUTTONUP:
                surukle = False
        if surukle:
            b.z = max(0, min(1, (pygame.mouse.get_pos()[0] - b.CUBUK.x) / b.CUBUK.w)) * SON
            b.yon, b.oynuyor = 1, False
        b.ilerle(dt)
        b.ciz()
        pygame.display.flip()


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Harflerden kurulan zambak bahçesi")
    a.add_argument("--resim", metavar="DOSYA.png", help="pencere açmadan tek kare kaydet")
    a.add_argument("--an", type=float, default=SON, help="kaydedilecek an (0-14)")
    a = a.parse_args()
    pygame.init()
    if a.resim:
        s = pygame.Surface((GEN, YUK + PANEL))
        pygame.display.set_mode((1, 1), pygame.HIDDEN)
        b = Bahce(s)
        b.z = b.zaman = max(0, min(SON, a.an))
        b.ciz()
        pygame.image.save(s, a.resim)
    else:
        calistir()
    pygame.quit()
