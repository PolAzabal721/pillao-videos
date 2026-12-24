"""Esqueleto del muñeco de palo y poses. Se usa para simular (con numpy) y lo lee palo.py al dibujar."""
import numpy as np, math, ctypes, os, subprocess
R = math.radians
NOM = "pelvis lomo pecho cuello cabeza nariz oreja homI homD cadI cadD".split() + [a + l for l in "ID" for a in ("brazo", "codo", "ante", "mano")] + [a + l for l in "ID" for a in ("muslo", "rodilla", "espin", "pie", "punta")] + [f"buf{l}{k}" for l in "ab" for k in range(5)]
I = {n: k for k, n in enumerate(NOM)}; N = len(NOM)
BR, AN, MU, ES = .66, .64, .76, .76   # largos: brazo, antebrazo, muslo, espinilla
def su(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def Rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def Ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def Rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def eul(x, y, z): return Rz(R(z)) @ Ry(R(y)) @ Rx(R(x))
def ik(a, b, l1, l2, polo):   # dos huesos: devuelve la articulación del medio
    d = b - a; L = np.linalg.norm(d); L2 = min(max(L, .25), (l1 + l2) * .998); u = d / (L + 1e-9); x = (L2 * L2 + l1 * l1 - l2 * l2) / (2 * L2); h = math.sqrt(max(0, l1 * l1 - x * x)); q = polo - u * (polo @ u); q /= np.linalg.norm(q) + 1e-9; return a + u * x + q * h, a + u * L2
def pose(raiz, giro=0, tr=(0, 0, 0), ca=(0, 0, 0), bi=(6, 10, 14), bd=(6, 10, 14), pies=None, pi=None, pd=None, manos=None):
    """raiz = pelvis. tr/ca = giro del tronco y de la cabeza (x adelante, y lado, z girar). bi/bd = brazo (adelante, afuera, codo). pies = [(pos, giro)…] apoyados, o pi/pd = (muslo, rodilla) en grados."""
    X = np.zeros((N, 3)); P0 = np.array(raiz, float); G = Rz(R(giro)); T1 = G @ eul(tr[0] * .4, tr[1] * .4, tr[2] * .4); T2 = G @ eul(*tr); s = lambda n, v: X.__setitem__(I[n], v)
    lo = P0 + T1 @ [0, 0, .40]; pe = lo + T2 @ [0, 0, .44]; cu = pe + T2 @ [0, 0, .34]; H = T2 @ eul(*ca); cb = cu + H @ [0, 0, .62]
    for n, v in (("pelvis", P0), ("lomo", lo), ("pecho", pe), ("cuello", cu), ("cabeza", cb), ("nariz", cb + H @ [0, -.5, 0]), ("oreja", cb + H @ [.5, 0, 0]), ("homI", pe + T2 @ [-.2, 0, .1]), ("homD", pe + T2 @ [.2, 0, .1]), ("cadI", P0 + G @ [-.15, 0, -.03]), ("cadD", P0 + G @ [.15, 0, -.03])): s(n, v)
    for l, sx, b in (("I", -1, bi), ("D", 1, bd)):
        h = X[I["hom" + l]]
        if manos and manos.get(l) is not None: co, ma = ik(h, np.array(manos[l], float), BR, AN, T2 @ np.array([sx * .5, .6, -.7]))
        else: A = T2 @ Ry(R(-b[1] * sx)) @ Rx(R(-b[0])); co = h + A @ [0, 0, -BR]; ma = co + A @ Rx(R(-b[2])) @ [0, 0, -AN]
        s("codo" + l, co); s("mano" + l, ma); s("brazo" + l, (h + co) / 2); s("ante" + l, (co + ma) / 2)
    for l, k, a in (("I", 0, pi), ("D", 1, pd)):
        c = X[I["cad" + l]]
        if a is not None: ro = c + G @ Rx(R(-a[0])) @ [0, 0, -MU]; an = ro + G @ Rx(R(-a[0] + a[1])) @ [0, 0, -ES]; f = G @ Rx(R(-a[0] + a[1])) @ [0, -.34, -.06]
        else: q, gp = pies[k]; ro, an = ik(c, np.array(q, float), MU, ES, G @ np.array([0, -1., .1])); f = Rz(R(gp)) @ [0, -.34, -.05]
        s("rodilla" + l, ro); s("pie" + l, an); s("muslo" + l, (c + ro) / 2); s("espin" + l, (ro + an) / 2); s("punta" + l, an + f)
    for l, sx in (("a", -.09), ("b", .10)):
        for k in range(5): s(f"buf{l}{k}", cu + T2 @ [sx + sx * .4 * k, .17 + .05 * k, -.02 - .21 * k])
    return X
def varillas():
    X = pose((0, 0, 1.7), pies=[((-.15, 0, .12), 0), ((.15, 0, .12), 0)], bi=(0, 0, 0), bd=(0, 0, 0)); c = []; D = lambda a, b: float(np.linalg.norm(X[I[a]] - X[I[b]]))
    def v(a, b, k=1., t=0, l=None): c.append((I[a], I[b], D(a, b) if l is None else l, k, t))
    for ab in ("pelvis lomo", "lomo pecho", "pecho cuello", "cuello cabeza", "cabeza nariz", "cabeza oreja", "nariz oreja", "cuello nariz", "cuello oreja", "pecho homI", "pecho homD", "homI homD", "cuello homI", "cuello homD", "pelvis cadI", "pelvis cadD", "cadI cadD", "lomo cadI", "lomo cadD"): v(*ab.split())
    v("lomo", "homI", .5); v("lomo", "homD", .5); v("pelvis", "pecho", .12); v("lomo", "cuello", .2); v("pecho", "cabeza", 1, 1, .62); v("pelvis", "pecho", 1, 1, .55)   # columna flexible, con tope
    for l in "ID":
        for a, b in (("hom", "brazo"), ("brazo", "codo"), ("codo", "ante"), ("ante", "mano")): v(a + l, b + l, 1, 0, (BR if b in ("brazo", "codo") else AN) / 2)
        v("hom" + l, "codo" + l, .6, 0, BR); v("codo" + l, "mano" + l, .6, 0, AN); v("hom" + l, "mano" + l, 1, 1, .34)
        for a, b in (("cad", "muslo"), ("muslo", "rodilla"), ("rodilla", "espin"), ("espin", "pie")): v(a + l, b + l, 1, 0, MU / 2)
        v("cad" + l, "rodilla" + l, .7, 0, MU); v("rodilla" + l, "pie" + l, .7, 0, ES); v("cad" + l, "pie" + l, 1, 1, .42); v("pie" + l, "punta" + l, 1, 0, .345); v("espin" + l, "punta" + l, .3, 0, .60); v("lomo", "rodilla" + l, 1, 1, .55)
    v("rodillaI", "rodillaD", 1, 1, .2); v("pieI", "pieD", 1, 1, .24)
    for l in "ab":
        v("cuello", f"buf{l}0", 1, 0, .2)
        for k in range(4): v(f"buf{l}{k}", f"buf{l}{k + 1}", 1, 0, .22)
        for k in range(3): v(f"buf{l}{k}", f"buf{l}{k + 2}", .04, 0, .43)
    for a, b, l in [("hom" + x, "codo" + x, BR) for x in "ID"] + [("codo" + x, "mano" + x, AN) for x in "ID"] + [("cad" + x, "rodilla" + x, MU) for x in "ID"] + [("rodilla" + x, "pie" + x, ES) for x in "ID"] + [("pelvis", "pecho", .84), ("pecho", "cuello", .34), ("cuello", "cabeza", .62)]: v(a, b, 1, 2, l * (1.55 if b != "cabeza" else 1.75)); v(a, b, 1, 1, l * (.6 if b != "cabeza" else .8))   # topes del estirón
    return c
RAD = np.array([.15, .14, .14, .12, .62, 0, 0, .12, .12, .13, .13] + [.10, .11, .10, .15] * 2 + [.12, .13, .12, .13, .11] * 2 + [.05] * 10); MASA = np.array([3, 2.2, 2.6, 1.2, 3.8, .14, .14, 1, 1, 1, 1] + [.5, .5, .4, .5] * 2 + [.8, .8, .6, .7, .35] * 2 + [.06] * 10)
def biblioteca():
    d = os.path.dirname(os.path.abspath(__file__)); so = "/tmp/palo_fisica.so"; subprocess.check_call(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", d + "/fisica.c", "-o", so, "-lm"]); return ctypes.CDLL(so)
class Mundo:
    """Un muñeco y sus pelotas. avanza(objetivo, fuerza) da un paso de 1/120 s."""
    def __init__(s, X, cajas, pelotas=(), hz=120):
        s.lib = biblioteca(); s.f = s.lib.paso; s.n = N + len(pelotas); s.x = np.vstack([X] + [np.array(q["pos"], float)[None] for q in pelotas]).copy(); s.hz = hz; s.sub = 8; h = 1 / hz / s.sub; s.h = h
        s.p = s.x.copy(); [s.p.__setitem__(N + k, s.x[N + k] - np.array(q.get("vel", (0, 0, 0)), float) * h) for k, q in enumerate(pelotas)]
        s.r = np.concatenate([RAD, [q["r"] for q in pelotas]]); s.w = np.concatenate([1 / MASA, [1 / q["m"] for q in pelotas]]); s.reb = np.concatenate([np.full(N, .22), [q.get("reb", .7) for q in pelotas]]); s.reb[I["cabeza"]] = .45
        c = varillas(); s.ci = np.array([q[:2] for q in c], np.int32); s.cl = np.array([q[2] for q in c]); s.ck = np.array([q[3] for q in c]); s.ct = np.array([q[4] for q in c], np.int32); s.b = np.array(cajas, float)
        pr = [(I["cabeza"], I[a + l]) for l in "ID" for a in ("mano", "ante", "rodilla", "pie", "punta", "espin")] + [(I["pecho"], I[a + l]) for l in "ID" for a in ("mano", "rodilla", "pie")] + [(I["pelvis"], I["mano" + l]) for l in "ID"] + [(I["mano" + l], I["rodilla" + m]) for l in "ID" for m in "ID"]
        for k in range(N, s.n): pr += [(j, k) for j in range(N) if RAD[j] > 0] + [(k, j) for j in range(k + 1, s.n)]
        s.pr = np.array(pr, np.int32); s.ult = None; s.roz = np.concatenate([np.full(N, .55), [q.get('roz', .03) for q in pelotas]]); s.quietas = set(range(N, s.n)); s.bl = np.zeros(s.n); s.kb = np.full(s.n, 2.2e-4); s.bl[I["cabeza"]] = .37; s.kb[I["cabeza"]] = 1.5e-4   # blando: cuánto se hunde antes de tocar «hueso»
        for k, q in enumerate(pelotas): s.bl[N + k] = q.get("bl", .15); s.kb[N + k] = q.get("kb", 2.2e-4)
        s.zr = .006; s.ck0 = s.ck.copy(); s.rig = np.array([len({NOM[a][:4], NOM[b][:4]} & {"nari", "orej", "homI", "homD", "cadI", "cadD"}) > 0 or NOM[a].startswith("buf") or NOM[b].startswith("buf") for a, b in s.ci]) | (s.ct > 0)
    def elastico(s, u):
        """u = 0 huesos firmes · 1 goma: brazos, piernas, columna y cuello se estiran y vuelven."""
        s.ck = np.where(s.rig, s.ck0, np.exp(np.log(np.maximum(s.ck0, 1e-4)) * (1 - u) + np.log(6e-4) * u))
        c_ = I['cuello']; m = np.array([c_ in (a, b) and (I['nariz'] in (a, b) or I['oreja'] in (a, b)) for a, b in s.ci]); s.ck[m] = np.exp(np.log(1e-5) * u)   # con el cuello estirado, que no le tuerza la cara
    def avanza(s, obj, fuerza, zeta=.62, g=23.):
        d = lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); e = lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_int)); T1 = np.vstack([obj, s.x[N:]]); T0 = T1 if s.ult is None else np.vstack([s.ult, s.x[N:]]); om = np.concatenate([np.broadcast_to(np.asarray(fuerza, float), (N,)), np.zeros(s.n - N)]).copy(); w = s.w.copy(); hit = np.zeros((s.n, 4)); T0 = T0.copy()
        for k in s.quietas: w[k] = 0
        D = ctypes.c_double; s.f(s.sub, D(s.h), 8, s.n, d(s.x), d(s.p), d(w), d(s.r), d(s.reb), len(s.ci), e(s.ci), d(s.cl), d(s.ck), e(s.ct), len(s.b), d(s.b), len(s.pr), e(s.pr), d(T0), d(T1), d(om), D(zeta), D(g), d(s.roz), d(s.bl), d(s.kb), D(s.zr), d(hit)); s.ult = obj.copy(); return s.x.copy(), hit

def esfera(n=12):
    """Esfera hecha con un cubo (cuadros regulares): vértices, caras de 4, triángulos y vecinos."""
    id_ = {}; V = []; F = []
    def ve(p): k = tuple(np.round(p, 5)); return id_.setdefault(k, len(V)) if k in id_ else (V.append(p), id_.setdefault(k, len(V) - 1))[1]
    g = np.tan(np.linspace(-math.pi / 4, math.pi / 4, n + 1))
    for ax in range(3):
        for sg in (-1, 1):
            q = [[None] * (n + 1) for _ in range(n + 1)]
            for i in range(n + 1):
                for j in range(n + 1): p = np.zeros(3); p[ax] = sg; p[(ax + 1) % 3] = g[i]; p[(ax + 2) % 3] = g[j]; q[i][j] = ve(p / np.linalg.norm(p))
            for i in range(n):
                for j in range(n): c = (q[i][j], q[i + 1][j], q[i + 1][j + 1], q[i][j + 1]); F.append(c if sg > 0 else c[::-1])
    T = [t for a, b, c, d in F for t in ((a, b, c), (a, c, d))]; ad = [set() for _ in V]
    for f in F:
        for a, b in zip(f, f[1:] + f[:1]): ad[a].add(b); ad[b].add(a)
    return np.array(V), F, np.array(T, np.int32), np.array([(sorted(a) + [-1] * 4)[:4] for a in ad], np.int32)
class Gelatina:
    """Cuerpo blando que sigue a un centro y un giro. paso(...) por cada 1/120 s; devuelve el desplazamiento de cada vértice en su propio sistema."""
    def __init__(s, lib, r, esc=(1, 1, 1), wg=38, ze=.16, wl=150, kp=2600, n=12):
        U, s.F, s.T, s.A = esfera(n); s.re = U * r * np.array(esc); s.lib = lib; s.par = (wg, ze, wl, kp); s.x = None; q = s.re[s.T]; s.V0 = float(np.einsum("ij,ij->i", q[:, 0], np.cross(q[:, 1], q[:, 2])).sum() / 6); s.no = np.zeros_like(s.re)
    def paso(s, c0, c1, R0, R1, cajas, esf, sub=10, hz=120):
        D = ctypes.c_double; d = lambda a: np.ascontiguousarray(a, float).ctypes.data_as(ctypes.POINTER(D)); e = lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        if s.x is None: s.x = (c0 + s.re @ R0.T).copy(order="C"); s.p = s.x - (c1 - c0) / sub
        S0 = np.array([q[0] for q in esf], float).reshape(-1, 3).copy(); S1 = np.array([q[1] for q in esf], float).reshape(-1, 3).copy(); sr = np.array([q[2] for q in esf], float); k = [np.ascontiguousarray(a, float) for a in (c0, c1, R0, R1, cajas)]; wg, ze, wl, kp = s.par
        s.lib.gel(sub, D(1 / hz / sub), len(s.re), d(s.x), d(s.p), d(s.re), len(s.T), e(s.T), 4, e(s.A), d(k[0]), d(k[1]), d(k[2]), d(k[3]), len(k[4]), d(k[4]), len(sr), d(S0), d(S1), d(sr), D(wg), D(ze), D(wl), D(kp), D(s.V0), d(s.no)); return (s.x - c1) @ R1 - s.re
def marco_cabeza(X):
    """Giro de la cabeza (columnas x, y, z) a partir de sus nodos; X: (…, nodos, 3)."""
    n_ = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9); f = n_(X[..., I["nariz"], :] - X[..., I["cabeza"], :]); l = n_(X[..., I["oreja"], :] - X[..., I["cabeza"], :]); z = n_(np.cross(l, -f)); return np.stack([np.cross(-f, z), -f, z], -1)
def rueda(C, r):
    """Giro de una pelota según lo que avanza."""
    B = np.eye(3); o = []
    for i in range(len(C)):
        d = C[i] - C[i - 1] if i else np.zeros(3); e = np.array([-d[1], d[0], 0]); a = np.linalg.norm(e) / r
        if 1e-6 < a < .5: u = e / np.linalg.norm(e); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); B = (np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K) @ B
        o.append(B)
    return np.array(o)
