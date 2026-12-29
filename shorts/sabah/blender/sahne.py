"""Sabah Shorts Blender sahneleri (nesne ve mekân, insan yok). Kullanım:
blender -b -P sahne.py -- <ad> <çıktı.png> <genişlik> <örnek>  (deneme: 720 48)"""
import bpy, sys, math, random
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]
AD, CIK, GEN, ORN = A[0], A[1], int(A[2]), int(A[3])
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = "CYCLES"; S.cycles.samples = ORN; S.cycles.use_denoising = True
S.render.resolution_x, S.render.resolution_y = GEN, GEN * 16 // 9
S.view_settings.exposure = 0.4
S.world = bpy.data.worlds.new("w"); S.world.use_nodes = True
WN = S.world.node_tree.nodes; WB = WN["Background"]

def gok(yuk, guc=1.0, aci=0.0):
    t = WN.new("ShaderNodeTexSky"); t.sky_type = "NISHITA"; t.sun_elevation = math.radians(yuk); t.sun_rotation = math.radians(aci)
    S.world.node_tree.links.new(t.outputs[0], WB.inputs[0]); WB.inputs[1].default_value = guc

def duz(renk, guc):
    WB.inputs[0].default_value = (*renk, 1); WB.inputs[1].default_value = guc

def mat(ad, renk, pur=0.5, met=0.0, gur=0.0, gurolcek=8.0, isik=0.0, renk2=None):
    m = bpy.data.materials.new(ad); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links
    p = n["Principled BSDF"]; p.inputs["Roughness"].default_value = pur; p.inputs["Metallic"].default_value = met
    if gur:
        tx = n.new("ShaderNodeTexNoise"); tx.inputs["Scale"].default_value = gurolcek; tx.inputs["Detail"].default_value = 8
        mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[0].default_value = gur
        r = n.new("ShaderNodeValToRGB"); l.new(tx.outputs["Fac"], r.inputs[0])
        r.color_ramp.elements[0].color = (*renk, 1); r.color_ramp.elements[1].color = (*(renk2 or [c * 0.55 for c in renk]), 1)
        l.new(r.outputs[0], p.inputs["Base Color"])
        b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.25; l.new(tx.outputs["Fac"], b.inputs["Height"]); l.new(b.outputs[0], p.inputs["Normal"])
    else:
        p.inputs["Base Color"].default_value = (*renk, 1)
    if isik:
        p.inputs["Emission Color"].default_value = (*renk, 1); p.inputs["Emission Strength"].default_value = isik
    return m

def kutu(ad, yer, olc, m, dondur=(0, 0, 0), yuv=0.02):
    bpy.ops.mesh.primitive_cube_add(location=yer, rotation=[math.radians(a) for a in dondur]); o = bpy.context.object
    o.name = ad; o.scale = [s / 2 for s in olc]; bpy.ops.object.transform_apply(scale=True)
    if yuv:
        b = o.modifiers.new("b", "BEVEL"); b.width = yuv; b.segments = 3
    o.data.materials.append(m); return o

def silindir(ad, yer, r, h, m, dondur=(0, 0, 0), ver=48, r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=ver, radius=r, depth=h, location=yer, rotation=[math.radians(a) for a in dondur])
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=ver, radius1=r, radius2=r2, depth=h, location=yer, rotation=[math.radians(a) for a in dondur])
    o = bpy.context.object; o.name = ad; o.data.materials.append(m); return o

def kure(ad, yer, olc, m, sub=2):
    bpy.ops.mesh.primitive_uv_sphere_add(location=yer, segments=48, ring_count=24); o = bpy.context.object
    o.name = ad; o.scale = olc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def zemin(m, boy=60, dalga=0.0, olcek=1.5, z=0):
    bpy.ops.mesh.primitive_plane_add(size=boy, location=(0, 0, z)); o = bpy.context.object
    if dalga:
        s = o.modifiers.new("s", "SUBSURF"); s.subdivision_type = "SIMPLE"; s.levels = s.render_levels = 7
        t = bpy.data.textures.new("t", "CLOUDS"); t.noise_scale = olcek
        d = o.modifiers.new("d", "DISPLACE"); d.texture = t; d.strength = dalga
    o.data.materials.append(m); return o

def isik(tur, yer, guc, renk=(1, 1, 1), olc=1.0, hedef=None):
    bpy.ops.object.light_add(type=tur, location=yer); o = bpy.context.object; o.data.energy = guc; o.data.color = renk
    if tur == "AREA": o.data.size = olc
    if tur == "SUN": o.data.angle = math.radians(3)
    if hedef: o.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat("-Z", "Y").to_euler()
    return o

def kamera(yer, hedef, mm=35, odak=None, f=4.0):
    bpy.ops.object.camera_add(location=yer); c = bpy.context.object
    c.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat("-Z", "Y").to_euler(); c.data.lens = mm
    if odak:
        c.data.dof.use_dof = True; c.data.dof.focus_distance = odak; c.data.dof.aperture_fstop = f
    S.camera = c

def dal(yer, uz, m, n=5):
    pts = [Vector(yer) + Vector((i * uz / 6, random.uniform(-.08, .08), .04 + random.uniform(0, .05))) for i in range(7)]
    c = bpy.data.curves.new("dal", "CURVE"); c.dimensions = "3D"; c.bevel_depth = 0.035; c.bevel_resolution = 4
    sp = c.splines.new("NURBS"); sp.points.add(len(pts) - 1)
    for p, v in zip(sp.points, pts): p.co = (*v, 1)
    sp.use_endpoint_u = True
    taper = None
    o = bpy.data.objects.new("dal", c); S.collection.objects.link(o); c.materials.append(m)
    for i in range(n):  # yan çatallar ve dikenler
        b = pts[random.randint(1, 5)]
        silindir("cat", b + Vector((0, .12, .05)), .012, .3, m, dondur=(random.uniform(50, 80), 0, random.uniform(-40, 40)), ver=8)
        for k in range(3):
            silindir("diken", b + Vector((random.uniform(-.15, .15), random.uniform(-.04, .04), .07)), .008, .05, m, dondur=(random.uniform(-40, 40), random.uniform(-40, 40), 0), ver=6, r2=0)

AHSAP = lambda: mat("ahsap", (.45, .27, .14), .55, gur=1, gurolcek=3, renk2=(.25, .14, .07))

if AD == "yatak":  # S01
    duz((.05, .07, .15), .4)
    zemin(AHSAP()); kutu("duvar", (0, 2.2, 1.5), (8, .1, 3), mat("d", (.78, .72, .62), .9))
    kutu("duvar2", (-2.6, 0, 1.5), (.1, 6, 3), mat("d2", (.74, .68, .6), .9))
    kutu("karyola", (-.6, .9, .25), (1.6, 2.2, .5), AHSAP())
    kutu("yatak", (-.6, .9, .58), (1.5, 2.1, .25), mat("ç", (.92, .9, .86), .8), yuv=.08)
    kutu("yorgan", (-.6, .55, .74), (1.55, 1.4, .1), mat("y", (.25, .38, .32), .9, gur=.4, gurolcek=20), yuv=.05)
    kutu("yastık", (-.6, 1.75, .8), (1.0, .45, .18), mat("yas", (.95, .94, .9), .8), yuv=.08)
    kutu("komodin", (.65, 1.7, .3), (.55, .45, .6), AHSAP())
    silindir("abajur_ayak", (.6, 1.75, .75), .03, .3, mat("pir", (.8, .6, .3), .3, met=1))
    silindir("abajur", (.6, 1.75, 1.0), .2, .25, mat("kum", (1, .8, .55), .8, isik=6), r2=.13)
    isik("POINT", (.6, 1.75, .98), 80, (1, .7, .4))
    kutu("kuran", (.72, 1.6, .62), (.28, .2, .04), mat("yeşil", (.08, .3, .18), .5), dondur=(0, 0, 12))
    kutu("sayfa", (.72, 1.6, .645), (.26, .18, .01), mat("kag", (.95, .92, .82), .9), dondur=(0, 0, 12), yuv=0)
    kutu("pencere", (1.6, 2.14, 1.6), (1.0, .02, 1.2), mat("cam", (.5, .65, 1), .5, isik=2.5), yuv=0)
    isik("AREA", (1.6, 1.5, 1.6), 120, (.6, .7, 1), 1.2, hedef=(-.6, .9, .6))
    isik("AREA", (2, -2, 2.5), 60, (1, .85, .7), 3, hedef=(0, 1, .5))
    kamera((1.9, -1.6, 1.25), (-.1, 1.3, .7), 30, odak=3.2, f=2.8)
elif AD == "mezarlik":  # S04
    gok(4, 1.2, 160)
    zemin(mat("toprak", (.35, .38, .2), .9, gur=1, gurolcek=4, renk2=(.2, .25, .12)), 80, .25, 2)
    kutu("yol", (0, 8, .03), (1.4, 40, .06), mat("yol", (.6, .5, .38), .95, gur=1, gurolcek=6), yuv=0)
    tas = mat("tas", (.75, .73, .68), .8, gur=.6, gurolcek=12)
    for i in range(26):
        x = random.choice([-1, 1]) * random.uniform(1.4, 6); y = random.uniform(1, 24)
        kutu("mezar", (x, y, .35), (.08, .4, .7), tas, dondur=(random.uniform(-6, 6), 0, random.uniform(-8, 8)))
    for i in range(14):
        x = random.choice([-1, 1]) * random.uniform(2, 8); y = random.uniform(3, 30)
        silindir("selvi", (x, y, 2.5), .45, 5, mat("selvi", (.08, .2, .1), .9, gur=.8, gurolcek=15), r2=.02, ver=16)
    isik("SUN", (0, 0, 10), 3.5, (1, .78, .55), hedef=(0, 20, 0))
    v = kutu("sis", (0, 12, 2), (30, 40, 4), bpy.data.materials.new("sis"), yuv=0)
    m = v.data.materials[0]; m.use_nodes = True; nn = m.node_tree.nodes; nn.remove(nn["Principled BSDF"])
    vs = nn.new("ShaderNodeVolumePrincipled"); vs.inputs["Density"].default_value = .025; vs.inputs["Color"].default_value = (1, .92, .85, 1)
    m.node_tree.links.new(vs.outputs[0], nn["Material Output"].inputs["Volume"])
    kamera((0, -3, 1.4), (0, 15, 1.2), 40)
elif AD == "hurma":  # S05
    duz((.9, .85, .75), .3)
    zemin(AHSAP())
    silindir("tabak", (0, 0, .015), .16, .03, mat("seramik", (.92, .9, .85), .2), ver=64)
    hm = mat("hurma", (.28, .1, .04), .35, gur=.7, gurolcek=40, renk2=(.12, .04, .02)); ic = mat("ic", (.75, .48, .2), .6, gur=.5, gurolcek=25)
    y = kure("yarim", (0, 0, .055), (.045, .022, .022), hm)
    kes = kutu("kes", (0, -.05, .055), (.2, .1, .1), ic, yuv=0); kes.hide_render = True; kes.display_type = "WIRE"
    b = y.modifiers.new("b", "BOOLEAN"); b.operation = "DIFFERENCE"; b.object = kes; b.solver = "EXACT"; b.material_mode = "TRANSFER"
    kure("tam", (-.09, .06, .048), (.045, .022, .022), hm).rotation_euler = (0, 0, .6)
    kure("tam2", (.08, .08, .048), (.045, .022, .022), hm).rotation_euler = (0, 0, -.4)
    isik("AREA", (.6, -.4, .5), 25, (1, .85, .65), .8, hedef=(0, 0, .05))
    isik("AREA", (-.4, .6, .3), 8, (.9, .9, 1), .5, hedef=(0, 0, .05))
    kamera((.12, -.32, .17), (0, 0, .045), 85, odak=.36, f=2.8)
elif AD == "dal":  # S06
    gok(5, 1.3, 120)
    zemin(mat("cim", (.3, .42, .15), .9, gur=1, gurolcek=10, renk2=(.45, .45, .2)), 120, .5, .8)
    kutu("yol", (0, 10, .02), (2.2, 60, .06), mat("toz", (.66, .52, .36), .95, gur=1, gurolcek=8, renk2=(.5, .38, .25)), yuv=0)
    dal((-.9, 2.2, .06), 1.9, mat("kabuk", (.3, .2, .12), .8, gur=.6, gurolcek=30))
    isik("SUN", (0, 0, 10), 4, (1, .8, .6), hedef=(-3, 20, 0))
    kamera((.3, -.4, .45), (-.1, 3, .1), 28, odak=2.5, f=4)
elif AD == "kuyu":  # S07
    gok(25, 1.0, 200)
    zemin(mat("kum", (.85, .68, .45), .9, gur=.6, gurolcek=3), 120, .8, .6)
    tas = mat("kuyutas", (.6, .55, .48), .9, gur=1, gurolcek=6, renk2=(.38, .33, .28))
    for i in range(18):
        a = i / 18 * 2 * math.pi
        for k in range(3):
            kutu("tas", (math.cos(a + k * .17) * .75, math.sin(a + k * .17) * .75, .15 + k * .22), (.28, .18, .2), tas, dondur=(0, 0, math.degrees(a)), yuv=.04)
    silindir("ic", (0, 0, .3), .62, .62, mat("koyu", (.06, .05, .04), .9))
    ah = AHSAP()
    kutu("dir1", (-.95, 0, .9), (.1, .1, 1.8), ah); kutu("dir2", (.95, 0, .9), (.1, .1, 1.8), ah)
    kutu("kiris", (0, 0, 1.78), (2.1, .12, .12), ah)
    silindir("ip", (0, 0, 1.2), .012, 1.1, mat("ip", (.6, .5, .35), .9))
    kure("ayakkabi", (.55, -.62, .72), (.13, .06, .05), mat("deri", (.35, .2, .1), .5, gur=.4, gurolcek=30)).rotation_euler = (0, 0, .5)
    isik("SUN", (0, 0, 10), 4.5, (1, .9, .75), hedef=(1, 2, 0))
    kamera((1.9, -2.6, 1.2), (0, 0, .6), 35, odak=3.2, f=5.6)
elif AD == "pencere":  # S02 sabah duası: pencere önünde tesbih
    gok(3, 1.4, 90)
    kutu("duvar", (0, 1, 1.5), (6, .15, 3), mat("d", (.85, .8, .72), .9))
    kutu("bosluk", (0, 1, 1.6), (1.6, .3, 1.6), mat("x", (1, 1, 1), 1), yuv=0).hide_render = True
    kutu("pervaz", (0, .85, .78), (1.8, .35, .06), AHSAP())
    for i in range(33):
        a = i / 33 * 2 * math.pi
        kure("tane", (math.cos(a) * .11, .8 + math.sin(a) * .07, .82), (.012, .012, .012), mat("kehribar", (.8, .45, .1), .2) if i == 0 else bpy.data.materials.get("kehribar"))
    isik("SUN", (0, 0, 10), 4, (1, .75, .5), hedef=(0, -3, 0))
    zemin(AHSAP(), 20, z=0)
    kamera((.35, .2, 1.0), (0, .9, .84), 60, odak=.75, f=2.8)
elif AD == "seccade":  # S03 sabah namazı: seccade ve ilk ışık
    duz((.35, .45, .75), .6)
    zemin(AHSAP()); kutu("duvar", (0, 2, 1.5), (6, .1, 3), mat("d", (.8, .76, .7), .9))
    kutu("seccade", (0, .4, .006), (.75, 1.25, .012), mat("halı", (.55, .08, .1), .9, gur=.8, gurolcek=25, renk2=(.8, .55, .15)), yuv=0)
    kutu("pencere", (.8, 1.94, 1.5), (.9, .02, 1.2), mat("cam", (.85, .75, 1), .5, isik=3), yuv=0)
    isik("AREA", (.8, 1.6, 1.5), 150, (1, .82, .7), 1, hedef=(0, .4, 0))
    kamera((-1.2, -1.4, 1.1), (0, .6, .1), 30, odak=2, f=4)
elif AD == "terazi":  # S08 terazi
    duz((.95, .9, .85), .9)
    pir = mat("pirinc", (.85, .62, .3), .25, met=1)
    silindir("ayak", (0, 0, .05), .25, .1, pir); silindir("direk", (0, 0, .7), .03, 1.3, pir)
    kutu("kol", (0, 0, 1.35), (1.4, .05, .05), pir, yuv=.01)
    for x in (-.65, .65):
        for a in range(3):
            silindir("zincir", (x + math.cos(a * 2.1) * .12, math.sin(a * 2.1) * .12, 1.05), .004, .6, pir)
        silindir("kefe", (x, 0, .75), .22, .05, pir, r2=.16)
    kure("kalp", (.65, 0, .83), (.06, .06, .06), mat("kalp", (1, .55, .3), .3, isik=4))
    isik("AREA", (1.5, -1.5, 2), 120, (1, .9, .8), 2, hedef=(0, 0, .8))
    kamera((0, -2.6, 1.0), (0, 0, .85), 40, odak=2.6, f=4)
elif AD == "defter":  # S10 defter
    duz((.95, .95, 1), 1.0)
    silindir("masa", (0, 0, .5), .6, .04, AHSAP())
    kutu("kapak", (0, 0, .54), (.42, .3, .03), mat("deri", (.35, .18, .08), .5, gur=.3, gurolcek=30), yuv=.01)
    kutu("sayfa", (0, 0, .558), (.4, .28, .01), mat("kag", (.96, .93, .84), .9), yuv=0)
    isik("AREA", (0, 0, 2), 80, (1, .95, .85), 1, hedef=(0, 0, .5))
    kamera((0, -.9, .95), (0, 0, .54), 50, odak=.97, f=2.8)
elif AD == "cay":  # S09 iki çay bardağı, sabah sofrası
    duz((.95, .9, .8), .5)
    kutu("masa", (0, 0, .4), (1.2, .8, .05), AHSAP())
    cam = bpy.data.materials.new("cam"); cam.use_nodes = True
    g = cam.node_tree.nodes.new("ShaderNodeBsdfGlass"); cam.node_tree.links.new(g.outputs[0], cam.node_tree.nodes["Material Output"].inputs[0])
    for x in (-.12, .12):
        silindir("bardak", (x, 0, .47), .03, .09, cam, r2=.035); silindir("cay", (x, 0, .46), .028, .07, mat("cay", (.5, .12, .03), .1), r2=.032)
        silindir("tabak", (x, 0, .428), .06, .008, mat("t", (.9, .88, .84), .2))
    kure("simit", (0, -.18, .44), (.08, .08, .025), mat("simit", (.7, .4, .15), .6, gur=.6, gurolcek=40))
    isik("AREA", (.8, -.6, 1), 60, (1, .8, .6), 1, hedef=(0, 0, .45))
    kamera((.2, -.75, .62), (0, 0, .46), 50, odak=.8, f=2.8)
else:
    raise SystemExit(f"bilinmeyen sahne {AD}")
S.render.filepath = CIK
bpy.ops.render.render(write_still=True)
