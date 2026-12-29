"""Lata em 3D no Blender (pip install bpy, Python 3.13), sem IA e sem crédito.
uso: python3.13 lata.py rotulo saida.png largura altura elevacao giro amostras [zoom]"""
import bpy, sys, math, pathlib
AQ = pathlib.Path(__file__).resolve().parent / 'imagens'
rot, sai, LW, LH, elev, giro, am = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:8]); zoom = float(sys.argv[8]) if len(sys.argv) > 8 else 1
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
Z0, Z1 = .22, 3.92
P = [(0, .10), (.70, .02), (.76, 0), (.80, .03), (.82, .10), (.93, .22), (.985, .32), (1, .42), (1, 3.62), (.985, 3.72), (.93, 3.84), (.885, 3.92), (.87, 3.98), (.905, 4.01), (.915, 4.05), (.905, 4.09), (.875, 4.10), (.855, 4.07), (.84, 3.99), (.80, 3.97), (0, 3.97)]
def suave(P):
    s = [P[0]]
    for a, b in zip(P, P[1:]):
        n = 40 if b[1] - a[1] > 2 else 3
        s += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    return s
P = suave(P); N = 256
v = [(r * math.sin(2 * math.pi * k / N), -r * math.cos(2 * math.pi * k / N), z) for r, z in P for k in range(N + 1)]
f, uv, mt = [], [], []
for i in range(len(P) - 1):
    for k in range(N):
        a = i * (N + 1) + k; f.append((a, a + 1, a + N + 2, a + N + 1))
        U = lambda k: (k / N + .5) % 1 if k < N or True else 0
        u0, u1 = k / N + .5, (k + 1) / N + .5
        w = lambda z: (z - Z0) / (Z1 - Z0)
        uv += [(u0, w(P[i][1])), (u1, w(P[i][1])), (u1, w(P[i + 1][1])), (u0, w(P[i + 1][1]))]
        zm = (P[i][1] + P[i + 1][1]) / 2
        mt.append(0 if Z0 < zm < Z1 and P[i][0] > .87 and i < len(P) - 18 else 1)
me = bpy.data.meshes.new('lata'); me.from_pydata(v, [], f); lay = me.uv_layers.new()
for l, c in zip(lay.data, uv): l.uv = c
ob = bpy.data.objects.new('lata', me); sc.collection.objects.link(ob)
def mat(nome, cor, metal, rug, img=None):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = cor; b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rug
    if img:
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(str(img)); m.node_tree.links.new(t.outputs[0], b.inputs['Base Color'])
    return m
lin = lambda h: tuple(((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (1, 3, 5)) + (1,)
ouro = mat('ouro', lin('#e9c27a'), .85, .32)
me.materials.append(mat('rotulo', (1, 1, 1, 1), 0, .38, AQ / f'rotulo-{rot}.png')); me.materials.append(ouro)
for p, i in zip(me.polygons, mt): p.material_index = i; p.use_smooth = True
# anel
bpy.ops.mesh.primitive_torus_add(major_radius=.25, minor_radius=.055, location=(0, -.16, 4.05), major_segments=64)
a = bpy.context.object; a.scale = (.85, 1.15, .5); a.data.materials.append(ouro)
for p in a.data.polygons: p.use_smooth = True
bpy.ops.mesh.primitive_cylinder_add(radius=.13, depth=.05, location=(0, .1, 4.05), vertices=48); bpy.context.object.data.materials.append(ouro)
ob.rotation_euler[2] = math.radians(giro)
# luz
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (1, .95, .9, 1); bg.inputs[1].default_value = .42
def area(loc, tam, e, cor=(1, .96, .9)):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = tam[0]; l.shape = 'RECTANGLE'; l.size_y = tam[1]; l.color = cor
    o = bpy.data.objects.new('a', l); o.location = loc; sc.collection.objects.link(o)
    from mathutils import Vector
    o.rotation_euler = (Vector((0, 0, 2.1)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
area((-4.2, -4.5, 3.6), (1.6, 6), 225); area((5, -2.2, 3), (.8, 6), 95, (1, .85, .7)); area((0, -2, 8), (4, 4), 80)
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; alt = 4.45 if zoom == 1 else 4.45 / zoom
cam.ortho_scale = max(alt, alt * LW / LH); c = bpy.data.objects.new('c', cam); e = math.radians(elev)
c.location = (0, -12 * math.cos(e), 2.05 + 12 * math.sin(e)); c.rotation_euler = (math.pi / 2 - e, 0, 0); sc.collection.objects.link(c); sc.camera = c
r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(am); sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
r.film_transparent = True; r.resolution_x, r.resolution_y = int(LW), int(LH); r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'; r.filepath = str(pathlib.Path(sai).resolve()); bpy.ops.render.render(write_still=True)
