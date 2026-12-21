"""Tiny flat-shaded low-poly 3D renderer on numpy + cairo.

Pastel, cartoon look: every face is one flat colour, soft lighting, no cast shadows.
Painter's algorithm (faces sorted far to near, back faces culled)."""
import math

import cairo
import numpy as np

W, H = 1080, 1920


# ---------- colours ----------
def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def mix(a, b, p):
    a = hexrgb(a) if isinstance(a, str) else a
    b = hexrgb(b) if isinstance(b, str) else b
    return a * (1 - p) + b * p


# ---------- meshes ----------
class Mesh:
    def __init__(self, v, faces, convex=False):
        self.v = np.asarray(v, float)
        self.f = [list(f) for f in faces]
        if convex:  # orient every face away from the centre
            c = self.v.mean(0)
            for i, f in enumerate(self.f):
                p = self.v[f]
                if np.dot(_newell(p), p.mean(0) - c) < 0:
                    self.f[i] = f[::-1]


def _newell(p):
    q = np.roll(p, -1, 0)
    return np.array([np.sum((p[:, 1] - q[:, 1]) * (p[:, 2] + q[:, 2])),
                     np.sum((p[:, 2] - q[:, 2]) * (p[:, 0] + q[:, 0])),
                     np.sum((p[:, 0] - q[:, 0]) * (p[:, 1] + q[:, 1]))])


def lathe(profile, n=10):
    """Surface of revolution around Y. profile = [(radius, y), ...]; walk it up the outside
    (and down the inside, for bowls) so the normals point out."""
    v, f = [], []
    m = len(profile)
    for r, y in profile:
        for j in range(n):
            a = 2 * math.pi * j / n
            v.append((r * math.cos(a), y, r * math.sin(a)))
    for i in range(m - 1):
        for j in range(n):
            j2 = (j + 1) % n
            f.append([i * n + j, (i + 1) * n + j, (i + 1) * n + j2, i * n + j2])
    for i in (0, m - 1):  # caps when the profile does not close on the axis
        if profile[i][0] > 1e-6:
            ring = [i * n + j for j in range(n)]
            f.append(ring if i == 0 else ring[::-1])
    return Mesh(v, f)


def icosphere(sub=1):
    t = (1 + 5 ** 0.5) / 2
    v = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
         (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    v = [np.array(p, float) / np.linalg.norm(p) for p in v]
    for _ in range(sub):
        cache, nf = {}, []

        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in cache:
                p = v[a] + v[b]
                v.append(p / np.linalg.norm(p))
                cache[k] = len(v) - 1
            return cache[k]
        for a, b, c in f:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            nf += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        f = nf
    return Mesh(v, f, convex=True)


def box():
    v = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return Mesh(v, f, convex=True)


def cylinder(n=8):
    return Mesh(lathe([(1, -1), (1, 1)], n).v, lathe([(1, -1), (1, 1)], n).f, convex=True)


def hemisphere(n=10, rings=3):
    prof = [(math.cos(a), math.sin(a)) for a in np.linspace(0, math.pi / 2, rings + 1)]
    prof[-1] = (0.0, 1.0)
    return Mesh(lathe(prof, n).v, lathe(prof, n).f, convex=True)  # flat cap at y = 0, dome up


SPHERE = icosphere(1)
BOX = box()
CYL = cylinder(8)
HEMI = hemisphere()


# ---------- scene ----------
def rot(rx=0, ry=0, rz=0):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Y @ X @ Z


class Scene:
    def __init__(self):
        self.items = []

    def add(self, mesh, color, pos=(0, 0, 0), scale=1.0, r=(0, 0, 0), layer=1, cull=True, bias=0.0):
        s = np.broadcast_to(np.asarray(scale, float), (3,))
        if s.min() <= 1e-4:
            return
        wv = (mesh.v * s) @ rot(*r).T + np.asarray(pos, float)
        col = hexrgb(color) if isinstance(color, str) else np.asarray(color, float)
        self.items.append((layer, wv, mesh.f, col, cull, bias))


LIGHT = np.array([-0.45, 0.8, 0.55])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def render(ctx, scene, eye, target, fov=38, cx=W / 2, cy=H / 2):
    eye, target = np.asarray(eye, float), np.asarray(target, float)
    fwd = target - eye
    fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, [0, 1, 0])
    right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    foc = (W / 2) / math.tan(math.radians(fov) / 2)
    polys = []
    for layer, wv, faces, col, cull, bias in scene.items:
        rel = wv - eye
        cam = np.stack([rel @ right, rel @ up, rel @ fwd], 1)
        for f in faces:
            p = wv[f]
            n = _newell(p)
            ln = np.linalg.norm(n)
            if ln < 1e-12:
                continue
            n /= ln
            c = p.mean(0)
            if cull and np.dot(n, eye - c) <= 0:
                continue
            z = cam[f, 2]
            if z.min() < 0.05:
                continue
            shade = 0.80 + 0.20 * max(0.0, float(np.dot(n, LIGHT))) + 0.04 * n[1]
            rgb = np.clip(col * shade, 0, 1)
            sx = cx + foc * cam[f, 0] / z
            sy = cy - foc * cam[f, 1] / z
            polys.append((layer, -float(np.linalg.norm(c - eye)) + bias, sx, sy, rgb))
    polys.sort(key=lambda q: (q[0], q[1]))
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_width(1.4)
    for _, _, sx, sy, rgb in polys:
        ctx.move_to(sx[0], sy[0])
        for x, y in zip(sx[1:], sy[1:]):
            ctx.line_to(x, y)
        ctx.close_path()
        ctx.set_source_rgb(*rgb)
        ctx.fill_preserve()
        ctx.stroke()
