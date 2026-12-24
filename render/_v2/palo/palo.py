# Muñeco de palo con cara: dibuja la simulación (sim.npz) con tubos que se doblan. Se carga desde escenas.py, después de decorados.py, sets.py y piezas_ab.py.
import numpy as np
from mathutils import Matrix
sys.path.insert(0, os.path.join(P, "..", "_v2", "palo")); import cuerpo as CU
IX = CU.I; NN = CU.N
def nrm(v): return v / (np.linalg.norm(v) + 1e-9)
class Tubo:
    """Tubo que pasa por una cadena de nodos. fuelle = (índice del nodo, largo): anillos de acordeón en la articulación. zonas = [(desde, hasta, material)] en 0-1 del largo."""
    def __init__(s, g, nodos, r, mats, reposo, fuelles=(), zonas=(), plano_=None, nr=16, fin=(1, 1), paso=.03):
        s.no = nodos; s.r = r; s.nr = nr; s.pl = plano_; Q = np.array(reposo, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); s.L = L[-1]; s.Ls = np.diff(L); u = list(np.arange(0, s.L, paso)) + [s.L]
        for n, la in fuelles: u += list(np.arange(L[n] - la / 2, L[n] + la / 2, .0085))
        u = np.array(sorted(set(np.round(np.clip(u, 0, s.L), 4)))); s.u = u; s.k = np.clip(np.searchsorted(L, u, side="right") - 1, 0, len(Q) - 2); s.f = (u - L[s.k]) / (L[s.k + 1] - L[s.k]); ra = np.ones(len(u)); a = r if plano_ is None else plano_[1]
        for lado, q in ((0, u), (1, s.L - u)):
            if fin[lado]: m = q < a; ra[m] = np.sqrt(np.clip(1 - (1 - q[m] / a) ** 2, .0004, 1))
        s.zf = np.zeros(len(u), bool)
        for n, la in fuelles: d = np.abs(u - L[n]); m = d < la / 2; en = np.clip((la / 2 - d[m]) / .035, 0, 1); ra[m] *= 1 + en * (.10 + .17 * np.cos((u[m] - L[n]) * 2 * math.pi / .066)); s.zf |= m
        s.ra = ra; ns = len(u); th = np.arange(nr) * 2 * math.pi / nr; s.c, s.s = np.cos(th), np.sin(th); fa = [(i * nr + j, i * nr + (j + 1) % nr, (i + 1) * nr + (j + 1) % nr, (i + 1) * nr + j) for i in range(ns - 1) for j in range(nr)]
        me = bpy.data.meshes.new("tubo"); me.from_pydata([(0, 0, 0)] * (ns * nr), [], fa); [me.materials.append(m) for m in mats]; mi = np.zeros(ns - 1, int)
        for a0, b0, m in zonas: mi[(u[:-1] / s.L >= a0) & (u[:-1] / s.L < b0)] = m
        if len(fuelles) and len(mats) > 1: mi[s.zf[:-1]] = 1
        me.polygons.foreach_set("material_index", np.repeat(mi, nr)); me.polygons.foreach_set("use_smooth", [True] * len(fa)); s.me = me; s.o = enlaza(bpy.data.objects.new("tubo", me), g, (0, 0, 0), (0, 0, 0))
    def pon(s, X, ref, C=None, Nn=None, col=None, dv=None):
        Q = X; k = s.k; f = s.f[:, None]; A = np.vstack([2 * Q[0] - Q[1], Q, 2 * Q[-1] - Q[-2]]); p0, p1, p2, p3 = A[k], A[k + 1], A[k + 2], A[k + 3]; m1, m2 = (p2 - p0) / 2, (p3 - p1) / 2; f2, f3 = f * f, f * f * f
        c = (2 * f3 - 3 * f2 + 1) * p1 + (f3 - 2 * f2 + f) * m1 + (-2 * f3 + 3 * f2) * p2 + (f3 - f2) * m2; t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
        a = ref - t[0] * (ref @ t[0]); a = nrm(a) if np.linalg.norm(a) > .05 else nrm(np.cross(t[0], [.3, .8, .5])); aa = np.empty_like(c)
        for i in range(len(c)): a = a - t[i] * (a @ t[i]); a = a / (np.linalg.norm(a) + 1e-9); aa[i] = a
        bb = np.cross(t, aa); rr = (s.ra * (s.r if s.pl is None else 1))[:, None, None]; w, h = (1, 1) if s.pl is None else s.pl; rr = rr if col is None else rr * s.estira(X)[:, None, None]; of = rr * (aa[:, None] * (s.c * w)[None, :, None] + bb[:, None] * (s.s * h)[None, :, None])
        if C is not None:   # choque: se aplasta contra lo que toca y se ensancha a los lados
            q = C[k] * (1 - s.f) + C[k + 1] * s.f; n = Nn[k] * f0(1 - s.f) + Nn[k + 1] * f0(s.f); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; d = np.einsum("ijk,ik->ij", of, n); of = of * (1 + .22 * q)[:, None, None] - n[:, None] * (d * ((.62 if col is None else .5) * q)[:, None])[:, :, None]; c = c + n * (q * .30 * (s.r if s.pl is None else 0))[:, None]
        v = c[:, None] + of
        if col is not None: v = hunde(v.reshape(-1, 3), *col).reshape(v.shape)
        s.me.vertices.foreach_set("co", v.astype(np.float32).ravel()); s.me.update()
    def estira(s, X):
        L = np.linalg.norm(np.diff(X, axis=0), axis=1); k = np.clip((s.Ls / (L + 1e-6)) ** .5, .66, 1.3); m = np.concatenate([[k[0]], (k[1:] + k[:-1]) / 2, [k[-1]]]); return m[s.k] * (1 - s.f) + m[s.k + 1] * s.f
def hunde(v, cajas, esferas):   # saca los vértices que se han metido en un escalón, el suelo o una pelota: queda la marca exacta
    for c, r in esferas: d = v - c; l = np.linalg.norm(d, axis=1); m = l < r; v[m] = c + d[m] / (l[m][:, None] + 1e-9) * r
    for b in cajas:
        m = (v[:, 0] > b[0]) & (v[:, 0] < b[3]) & (v[:, 1] > b[1]) & (v[:, 1] < b[4]) & (v[:, 2] > b[2]) & (v[:, 2] < b[5])
        if m.any(): q = v[m]; dx = b[3] - q[:, 0]; dz = b[5] - q[:, 2]; a = dz <= dx * 1.0; q[a, 2] = b[5] + .004; q[~a, 0] = b[3] + .004; v[m] = q
    return v
def f0(a): return a[:, None]
def parche(r, w, h, x0, z0, m, p, n=10, sep=.008):   # trozo de esfera con una imagen (boca, coloretes)
    v = []; uv = []; fa = []
    for j in range(n + 1):
        for i in range(n + 1): x = x0 + (i / n - .5) * w; z = z0 + (j / n - .5) * h; q = max(.02, r * r - x * x - z * z); d = Vector((x, -math.sqrt(q), z)).normalized() * (r + sep); v.append(d); uv.append((i / n, j / n))
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; fa.append((a, a + 1, a + n + 2, a + n + 1))
    me = bpy.data.meshes.new("pa"); me.from_pydata(v, [], fa); u = me.uv_layers.new()
    for l in me.loops: u.data[l.index].uv = uv[l.vertex_index]
    me.materials.append(m)
    for f in me.polygons: f.use_smooth = True
    return enlaza(bpy.data.objects.new("pa", me), p, (0, 0, 0), (0, 0, 0))
class PelotaBlanda:
    """Pelota de playa de malla fina (gajos limpios) que copia la deformación de la gelatina."""
    def __init__(s, g, r, c1, c2="#ffffff"):
        s.o = pelota(g, r, c1, c2); s.v = np.array([tuple(q.co) for q in s.o.data.vertices]); U, _, _, _ = CU.esfera(12); s.re = U * r; D = np.linalg.norm(s.re[None] - s.v[:, None], axis=2); s.i = np.argsort(D, axis=1)[:, :5]; w = 1 / (np.take_along_axis(D, s.i, 1) + .02 * r) ** 2; s.w = w / w.sum(1, keepdims=True)
    def pon(s, d): s.o.data.vertices.foreach_set("co", (s.v + np.einsum("ij,ijk->ik", s.w, d[s.i])).astype(np.float32).ravel()); s.o.data.update()
class Blanda:
    """Malla de gelatina: recibe el desplazamiento de cada vértice. Lo que va pegado (ojos, boca…) la sigue con ancla() y campo()."""
    def __init__(s, p, r, esc, mats, mat_de=None):
        U, F, _, _ = CU.esfera(12); s.re = U * r * np.array(esc); me = bpy.data.meshes.new("bl"); me.from_pydata([tuple(v) for v in s.re], [], F); [me.materials.append(m) for m in mats]; me.polygons.foreach_set("use_smooth", [True] * len(F))
        if mat_de: me.polygons.foreach_set("material_index", [mat_de(s.re[list(f)].mean(0)) for f in F])
        s.me = me; s.o = enlaza(bpy.data.objects.new("bl", me), p, (0, 0, 0), (0, 0, 0)); q = s.o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 2; s.d = np.zeros_like(s.re)
    def pon(s, d): s.d = d; s.me.vertices.foreach_set("co", (s.re + d).astype(np.float32).ravel()); s.me.update()
    def pesos(s, P, k=5): D = np.linalg.norm(s.re[None] - np.asarray(P, float)[:, None], axis=2); i = np.argsort(D, axis=1)[:, :k]; w = 1 / (np.take_along_axis(D, i, 1) + .012) ** 2; return i, w / w.sum(1, keepdims=True)
    def campo(s, iw): return np.einsum("ij,ijk->ik", iw[1], s.d[iw[0]])
    def ancla(s, a, k=22): D = np.linalg.norm(s.re - np.asarray(a, float), axis=1); i = np.argsort(D)[:k]; w = np.exp(-(D[i] / .2) ** 2); return i, w / w.sum()
    def afin(s, an):   # cómo se ha deformado la zona del ancla: (desplazamiento, matriz 3x3 con límites)
        i, w = an; P0 = s.re[i]; P1 = P0 + s.d[i]; m0, m1 = w @ P0, w @ P1; A0, A1 = (P0 - m0) * w[:, None] ** .5, (P1 - m1) * w[:, None] ** .5; l = 2.5e-3; M = np.linalg.solve(A0.T @ A0 + l * np.eye(3), A0.T @ A1 + l * np.eye(3)).T; U, S, V = np.linalg.svd(M); return m0, m1, U @ np.diag(np.clip(S, .45, 1.5)) @ V
def estrella(p, r=.13, m=None):
    import bmesh
    bm = bmesh.new(); vs = [bm.verts.new((math.sin(k * math.pi / 5) * (r if k % 2 == 0 else r * .46), -.03, math.cos(k * math.pi / 5) * (r if k % 2 == 0 else r * .46))) for k in range(10)]; fc = bm.faces.new(vs); q = bmesh.ops.extrude_face_region(bm, geom=[fc]); bmesh.ops.translate(bm, vec=(0, .06, 0), verts=[e for e in q["geom"] if isinstance(e, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("es"); bm.to_mesh(me); bm.free(); me.materials.append(m or mat("#ffd23f", .3, 0, 1.2)); return enlaza(bpy.data.objects.new("es", me), p, (0, 0, 0), (0, 0, 0))
class Palo:
    RC = .62
    def __init__(s, g, sim, blanda=False, cuerpo="#20222f", fuelle="#4a4f6a", cabeza="#fff0da", bufanda="#e63a4a", bufanda2="#ffffff", zap="#ff4a55", calc="#ffffff", rayas="#e63a4a"):
        s.D = sim; s.X = sim["x"]; s.hz = int(sim["hz"]); h = sim["h"]; T_, n_ = h.shape[:2]; s.g = g; s.emos = [(-9, "normal", 0)]; s.mira = [(-9, (0, 0), 0)]; s.dedos = [(-9, .35, .35, 0)]; s.voz = None; s.mareo = [(0, 0)]; s.sem = .7
        C = np.zeros((T_, n_), np.float32); Nn = np.zeros((T_, n_, 3), np.float32); Nn[0, :, 2] = -1; dec = math.exp(-1 / s.hz / .11)   # memoria del choque: sube de golpe y se deshace poco a poco
        for i in range(1, T_): c = np.clip((h[i, :, 0] - 1.2) / 8, 0, 1); C[i] = np.maximum(C[i - 1] * dec, c); m = c >= C[i - 1] * dec; m &= h[i, :, 0] > .2; Nn[i] = np.where(m[:, None], h[i, :, 1:], Nn[i - 1])
        s.C, s.Nn = C, Nn; X0 = CU.pose((0, 0, 1.7), pies=[((-.15, 0, .13), 0), ((.15, 0, .13), 0)], bi=(0, 0, 0), bd=(0, 0, 0)); mc = mat(cuerpo, .34); mf = mat(fuelle, .5); bl = tela(calc, .85, 34); ra = tela(rayas, .85, 34); q = lambda *n: [IX[k] for k in n]
        s.tu = []; tr = q("pelvis", "lomo", "pecho", "cuello", *(["cabeza"] if blanda else [])); s.tu.append(Tubo(g, tr, .15, [mc, mf], X0[tr], fuelles=((1, .22), (3, .24)) if blanda else ((1, .22),)))
        for l in "ID":
            b = q("pecho", "hom" + l, "brazo" + l, "codo" + l, "ante" + l, "mano" + l); s.tu.append(Tubo(g, b, .098, [mc, mf], X0[b], fuelles=((3, .34),)))
            b = q("pelvis", "cad" + l, "muslo" + l, "rodilla" + l, "espin" + l, "pie" + l); s.tu.append(Tubo(g, b, .118, [mc, mf, bl, ra], X0[b], fuelles=((3, .38),), zonas=((.76, 1.1, 2), (.785, .81, 3), (.83, .855, 3))))
        s.bu = [Tubo(g, [IX["cuello"]] + [IX[f"buf{l}{k}"] for k in range(5)], .1, [tela(bufanda, .9, 26, .5), tela(bufanda2, .9, 26, .5)], np.vstack([X0[IX["cuello"]], X0[IX[f"buf{l}0"]:IX[f"buf{l}4"] + 1]]), zonas=((.70, .78, 1), (.86, .94, 1)), plano_=(.15, .04), nr=14) for l in "ab"]
        s.an = vac((0, 0, 0), g); mb = tela(bufanda, .9, 26, .5); bpy.ops.mesh.primitive_torus_add(major_radius=.175, minor_radius=.095, major_segments=36, minor_segments=14); o = bpy.context.object; o.data.materials.append(mb); [setattr(f, "use_smooth", True) for f in o.data.polygons]; o.parent = s.an; o.scale = (1, 1, 1.05); bpy.ops.mesh.primitive_torus_add(major_radius=.19, minor_radius=.085, major_segments=36, minor_segments=14); o = bpy.context.object; o.data.materials.append(mb); [setattr(f, "use_smooth", True) for f in o.data.polygons]; o.parent = s.an; o.location = (0, 0, -.12); o.rotation_euler = (R(9), R(-7), 0)
        s.ma = {}; s.za = {}
        for l, sx in (("I", -1), ("D", 1)):
            v = vac((0, 0, 0), g); bola(.145, (0, 0, -.03), mc, v, (1.05, .72, 1.12)); s.ma[l] = (v, [Tubo(g, None, .046, [mc], [(0, 0, 0), (0, 0, -.12), (0, 0, -.22)], nr=10, paso=.022) for _ in range(4)])
            z = vac((0, 0, 0), g); mz_ = mat(zap, .4); caja((.33, .60, .21), (0, -.15, -.005), mz_, z, .1); caja((.31, .30, .24), (0, .02, .07), mz_, z, .1); caja((.36, .64, .075), (0, -.15, -.10), mat("#ffffff", .5), z, .035); [caja((.2, .035, .03), (0, -.12 - .085 * k, .105 - .012 * k), mat("#ffffff", .6), z, .012) for k in range(3)]; s.za[l] = z
        # cabeza
        s.cab = vac((0, 0, 0), g); ch = mat(cabeza, .42); r = s.RC; s.bl = Blanda(s.cab, r, (1.03, 1, 1), [ch]) if blanda else None; blanda or bola(r, (0, 0, 0), ch, s.cab, (1.03, 1, 1)); s.oj = []; s.pa = []; s.ce = []; s.ru = [parche(r * 1.012, .30, .22, x * .36, -.13, matimg("rubor", .7, 0, True), s.cab) for x in (-1, 1)]
        for x in (-1, 1):
            o = vac((x * .215, -.535, .10), s.cab, (0, 0, x * 14)); bola(.2, (0, 0, 0), mat("#ffffff", .15), o, (.9, .34, 1.16)); q_ = vac((0, -.06, 0), o); bola(.112, (0, 0, 0), mat("#0c0a0c", .1), q_, (1, .3, 1.12)); bola(.034, (-.035, -.035, .045), mat("#ffffff", .1, 0, 1.5), q_, (1, .3, 1)); es = plano(.40, .46, (0, -.078, 0), matimg("x_espiral", .6, 0, True), o); s.oj.append((o, q_, es)); pa = vac((0, 0, 0), o); pa.scale = (.95, .62, 1.2); pb = vac((0, 0, 0), o); pb.scale = (.95, .60, 1.18); s.pa.append((media(.204, ch, pa), media(.204, ch, pb, 180))); c = vac((x * .215, -.56, .40), s.cab, (0, 0, x * 14)); caja((.30, .085, .085), (0, 0, 0), mc, c, .042); s.ce.append((c, x))
        s.bo = {b: parche(r * 1.015, .62, .56, 0, -.27, matimg("boca_" + b, .6, 0, True), s.cab, 14) for b in BOCAS}; s.pe = [Tubo(g, None, .05, [mc], [(0, 0, 0), (0, 0, .12), (0, 0, .24), (0, 0, .34)], nr=10) for _ in range(3)]; s.es = [estrella(g) for _ in range(5)]
        if blanda:
            s.G = sim["g0"]; s.aO = [s.bl.ancla((x * .215, -.55, .10)) for x in (-1, 1)]; s.aC = [s.bl.ancla((x * .215, -.50, .36)) for x in (-1, 1)]; s.aP = s.bl.ancla((0, .06, r * .98)); s.pv = {}
            for o in list(s.bo.values()) + s.ru: v = np.array([tuple(q.co) for q in o.data.vertices]); s.pv[o.name] = (v, s.bl.pesos(v))
    def en(s, A, ts):
        i = min(len(A) - 1.001, max(0, ts * s.hz)); a = int(i); u = i - a; return A[a] * (1 - u) + A[a + 1] * u
    def marco(s, f, ref):   # base ortonormal con -Y = f (adelante) y Z cerca de ref
        y = -nrm(f); z = nrm(ref - y * (ref @ y)); x = np.cross(y, z); return np.column_stack([x, y, z])
    def pon(s, ts, t=None):
        """ts = tiempo de la simulación; t = tiempo del vídeo (cara y voz)."""
        t = ts if t is None else t; X = s.en(s.X, ts); C = s.en(s.C, ts); Nn = s.en(s.Nn, ts); q = lambda n: X[IX[n]]; de = nrm(q("homD") - q("homI")); up = nrm(q("cuello") - q("pecho")); fr = nrm(np.cross(de, up)); s.fr = fr
        col = None
        if s.bl:
            tc = max(0, ts); bx = s.D["cajas"] if tc < 1.45 else s.D["cajas"][:-1]; lo, hi = X[:NN].min(0) - .3, X[:NN].max(0) + .3; bx = [b for b in bx if (b[:3] < hi).all() and (b[3:] > lo).all()]; ef = [(X[NN + j], r * .93) for j, r in enumerate(s.D["pel"]) if (X[NN + j] - r < hi).all() and (X[NN + j] + r > lo).all()]; col = (bx, ef)
        for n_, u in enumerate(s.tu): XX = X[u.no]; u.pon(XX, de, C[u.no], Nn[u.no], col)
        for u in s.bu: u.pon(X[u.no], de)
        M4 = lambda B, p: Matrix(np.vstack([np.hstack([B, np.asarray(p)[:, None]]), [0, 0, 0, 1]]).tolist()); s.an.matrix_basis = M4(np.column_stack([de, np.cross(up, de), up]), q("cuello") - up * .06)
        k = [d for d in s.dedos if d[0] <= t][-1]; k0 = [d for d in s.dedos if d[0] <= t - .1][-1:] or [k]; u = su((t - k[0]) / .12); cu = {"I": k0[0][1] * (1 - u) + k[1] * u, "D": k0[0][2] * (1 - u) + k[2] * u}
        for l, sx in (("I", -1), ("D", 1)):
            m, an, co = q("mano" + l), q("ante" + l), q("codo" + l); f = nrm(m - co); sd = np.cross(f, fr); sd = nrm(sd) if np.linalg.norm(sd) > .25 else nrm(np.cross(f, up)); pn = np.cross(sd, f); pn = pn if pn @ fr > 0 else -pn; v, de_ = s.ma[l]; c = C[IX["mano" + l]]; v.matrix_basis = M4(np.column_stack([np.cross(-pn, -f), -pn, -f]), m) @ Matrix.Diagonal((1 + .2 * c, 1 - .35 * c, 1 + .1 * c, 1)); lat = np.cross(f, pn); lat = lat if lat @ de * sx < 0 else -lat; g_ = cu[l]
            for j, tb in enumerate(de_):
                if j < 3: a = (.25 if (k[3] and l == "D" and j == 0) else g_) * 1.9; o0 = m + f * .10 + lat * (.075 - .075 * j); d0 = nrm(f + lat * (.28 - .28 * j) * (1 - g_)); l1 = .13
                else: a = .3 + g_ * .8; o0 = m + lat * .11 + f * .01; d0 = nrm(f * .5 + lat * (1 - .5 * g_)); l1 = .10
                if k[3] and l == "D" and j == 0: a = .05
                r1 = d0 * math.cos(a * .55) + pn * math.sin(a * .55); r2 = d0 * math.cos(a * 1.35) + pn * math.sin(a * 1.35); p1 = o0 + r1 * l1; tb.pon(np.array([o0, p1, p1 + r2 * l1 * .85]), lat)
            pi_, pt, es = q("pie" + l), q("punta" + l), q("espin" + l); f = nrm(pt - pi_); s.za[l].matrix_basis = M4(s.marco(f, nrm(es - pi_)), pi_)
        # cabeza: gira con la física y se aplasta al chocar
        cb = q("cabeza"); f = nrm(q("nariz") - cb); lx = nrm(q("oreja") - cb); B = np.column_stack([lx, -f, np.cross(lx, -f)]); B[:, 0] = np.cross(B[:, 1], B[:, 2]); c = float(C[IX["cabeza"]]); n = Nn[IX["cabeza"]]; n = nrm(n); S = np.eye(3) * (1 + .20 * c) - np.outer(n, n) * (.52 * c); s.cab.matrix_basis = M4(S @ B, cb + n * s.RC * .30 * c) if not s.bl else M4(B, cb); s.B = B; s.cb = cb
        if s.bl: s.bl.pon(s.en(s.G, ts).astype(float)); S = np.eye(3); p0, p1, Mp = s.bl.afin(s.aP)
        c1 = s.en(s.X, ts - .06); w = (cb - q("cuello")) - (c1[IX["cabeza"]] - c1[IX["cuello"]]); ww = -w * 1.1
        for j, tb in enumerate(s.pe): a = (j - 1) * .5; b0 = cb + S @ B @ (p1 + Mp @ (np.array([.10 * (j - 1), .06, s.RC * .98]) - p0) if s.bl else np.array([.10 * (j - 1), .06, s.RC * .98])); d0 = B @ (Mp if s.bl else np.eye(3)) @ nrm(np.array([math.sin(a), .25, math.cos(a)])); d1 = B @ nrm(np.array([math.sin(a) * 1.9 + .25, .1, .8])); L = (.13, .17, .12)[j]; tb.pon(np.array([b0 - d0 * .05, b0 + d0 * L * .6 + ww * .25, b0 + d0 * L * 1.1 + d1 * L * .5 + ww * .7, b0 + d0 * L * 1.2 + d1 * L * 1.35 + ww * 1.3]), B[:, 0])
        s.Xp = [X[NN + j] for j in range(len(s.D["pel"]))]
        s.cara(t); mr = any(a <= t < b for a, b in s.mareo)
        for j, e in enumerate(s.es): a = t * 4.4 + j * 2 * math.pi / 5; e.location = tuple(cb + np.array([math.cos(a) * .86, math.sin(a) * .5, .74 + .07 * math.sin(t * 7 + j)])) if mr else (0, 0, -60); e.rotation_euler = (0, R(20 * math.sin(t * 5 + j)), R(24 * math.cos(a)))
    def cara(s, t):
        E = EMO["normal"]
        for t0, n, d in s.emos:
            if t < t0: break
            u = 1 if d <= 0 else muelle((t - t0) / d); E = tuple(mz(a, b, u) for a, b in zip(E[:4], EMO[n][:4])) + (EMO[n][4],)
        emo = next((n for t0, n, d in reversed(s.emos) if t >= t0), "normal"); env, hab = voz(s.voz, t); f = s.sem; per = 2.9; bt = (t + f) % per; cie = max(0, 1 - abs(bt - .09) / .085) if bt < .19 else 0; mr = any(a <= t < b for a, b in s.mareo); cie = 0 if mr else cie; ap = E[2]; L = max(cl((1 - ap) * .86), cie); B = max({"feliz": .3, "pillo": .2, "sueno": .12, "enfado": .16}.get(emo, 0), cie * .28); mx, my = pista(s.mira, t, muelle); j = int((t + f) * 1.4); mx += .10 * (((j * 37) % 11) / 5 - 1); my += .06 * (((j * 53) % 7) / 3 - 1)
        for i, ((o, q, es), (pa, pb)) in enumerate(zip(s.oj, s.pa)): o.scale = (1, 1, max(1 - (1 - min(1, ap)) * .25, ap)); q.location = (cl(mx, -1.1, 1.1) * .08, -.055, cl(my, -1.1, 1.1) * .085); q.scale = (E[3] if not mr else .001,) * 3; pa.rotation_euler = (R(-74 + 152 * L), 0, 0); pb.rotation_euler = (R(180 + 78 - 90 * B), 0, 0); es.scale = (1, 1, 1) if mr else (.001,) * 3; es.rotation_euler = (R(90), R((-1) ** i * t * 420), 0)
        for c, sx in s.ce: c.location = (sx * .215, -.56, .39 + E[0] + (.05 * env if hab else 0) - .05 * cie); c.rotation_euler = (0, R(-E[1] * sx), R(sx * 14))
        if s.bl:   # ojos, cejas, boca y coloretes se deforman con la piel
            for i, ((o, q, es), (c, sx)) in enumerate(zip(s.oj, s.ce)):
                x = (-1, 1)[i]; m0, m1, Md = s.bl.afin(s.aO[i]); o.matrix_basis = Matrix.Translation(Vector(m1 + Md @ (np.array([x * .215, -.535, .10]) - m0))) @ Matrix(Md.tolist()).to_4x4() @ Matrix.Rotation(R(x * 14), 4, "Z") @ Matrix.Diagonal((1, 1, o.scale[2], 1))
                e_ = c.rotation_euler.copy(); l_ = c.location.copy(); m0, m1, M2 = s.bl.afin(s.aC[i]); c.matrix_basis = Matrix.Translation(Vector(m1 + M2 @ (np.array(l_) - m0))) @ Matrix(M2.tolist()).to_4x4() @ e_.to_matrix().to_4x4()
            for o in [q[0] for q in s.oj] + [q[0] for q in s.ce]:   # si la pelota lo tapa, que no asome por delante
                p_ = s.cb + s.B @ np.array(o.matrix_basis.translation); hu = max([r - np.linalg.norm(p_ - s.Xp[j]) for j, r in enumerate(s.D["pel"])]); z_ = 1 - cl((hu - .02) / .05)
                if z_ < 1: o.matrix_basis = o.matrix_basis @ Matrix.Scale(max(.001, z_), 4)
        b = E[4]
        if hab: b = "a3" if env > .78 else "a2" if env > .46 else "a1" if env > .2 else ("o" if E[4] == "o" else "cerrada" if E[4] in ("risa", "cerrada") else "recta")
        for n, o in s.bo.items(): o.hide_render = n != b
        if s.bl:
            for o in [s.bo[b]] + s.ru: v, iw = s.pv[o.name]; o.data.vertices.foreach_set("co", (v + s.bl.campo(iw)).astype(np.float32).ravel()); o.data.update()
def pelota(g, r, c1="#ff7a2f", c2="#ffffff"):   # pelota de playa con gajos
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=r); me = bpy.data.meshes.new("pel"); bm.to_mesh(me); bm.free(); me.materials.append(mat(c1, .22)); me.materials.append(mat(c2, .22))
    for f in me.polygons: f.use_smooth = True; c = f.center; f.material_index = int((math.atan2(c.y, c.x) + math.pi) / (math.pi / 3)) % 2 if abs(c.z) < r * .93 else 1
    return enlaza(bpy.data.objects.new("pel", me), g, (0, 0, 0), (0, 0, 0))
