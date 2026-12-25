"""
Lapin Rogue — Character Base Generator for Blender
==================================================
Génère une base de character stylized low-poly inspirée du concept art.

Usage:
    Blender > Scripting > Open > sélectionner ce fichier > Run Script
    ou en ligne de commande :
    blender --background --python generate_rabbit.py

Résultat :
    - Collections organisées (Corps, Tête, Vêtements, Accessoires)
    - Mesh de base prêt pour rigging (armature)
    - Matériaux PBR de base
    - Export possible en FBX/GLTF pour Unity/Unreal/Godot

Testé avec Blender 3.6+ / 4.x
"""

import bpy
import math
from mathutils import Vector

# ============================================================
# NETTOYAGE DE LA SCÈNE
# ============================================================
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

for block in list(bpy.data.meshes):
    bpy.data.meshes.remove(block)
for block in list(bpy.data.materials):
    bpy.data.materials.remove(block)

# ============================================================
# MATÉRIAUX PBR
# ============================================================
def make_material(name, color, roughness=0.8, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat

MAT = {
    "fur_white":  make_material("Fur_White",  (0.96, 0.94, 0.91), 0.9),
    "fur_pink":   make_material("Fur_Pink",   (0.91, 0.71, 0.72), 0.8),
    "eye_dark":   make_material("Eye_Dark",   (0.02, 0.02, 0.02), 0.2, 0.3),
    "nose_pink":  make_material("Nose_Pink",  (0.83, 0.54, 0.54), 0.6),
    "hood_green": make_material("Hood_Green", (0.18, 0.29, 0.24), 0.7),
    "cape_green": make_material("Cape_Green", (0.12, 0.23, 0.18), 0.8),
    "gold":       make_material("Gold",       (0.83, 0.69, 0.22), 0.3, 0.9),
    "leather":    make_material("Leather",    (0.35, 0.23, 0.13), 0.8),
    "leather_dk": make_material("Leather_Dark",(0.23, 0.16, 0.09), 0.85),
    "metal":      make_material("Metal",      (0.53, 0.53, 0.53), 0.4, 0.8),
    "blade":      make_material("Blade",      (0.75, 0.75, 0.82), 0.2, 0.95),
    "tail":       make_material("Tail_Fluff", (0.98, 0.96, 0.93), 1.0),
}

# ============================================================
# COLLECTIONS
# ============================================================
def new_collection(name):
    coll = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(coll)
    return coll

COL_BODY   = new_collection("Corps")
COL_HEAD   = new_collection("Tête")
COL_CLOTH  = new_collection("Vêtements")
COL_ACC    = new_collection("Accessoires")

def link_to(obj, coll):
    for c in obj.users_collection:
        c.objects.unlink(obj)
    coll.objects.link(obj)

# ============================================================
# HELPERS
# ============================================================
def add_cylinder(name, radius, depth, location, mat, coll, vertices=12, rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    link_to(obj, coll)
    return obj

def add_sphere(name, radius, location, mat, coll, segments=16, rings=12, scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, radius=radius, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    link_to(obj, coll)
    return obj

def add_cube(name, size, location, mat, coll, scale=(1,1,1), rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=size, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    link_to(obj, coll)
    return obj

def add_cone(name, r1, r2, depth, location, mat, coll, rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    link_to(obj, coll)
    return obj

# ============================================================
# CORPS
# ============================================================
print("🔨 Génération du corps...")

# Jambes
for side, x in [("L", -0.18), ("R", 0.18)]:
    add_cylinder(f"Jambe_{side}", 0.13, 0.7, (x, 0, 0.55), MAT["leather_dk"], COL_BODY)
    add_cylinder(f"Botte_{side}", 0.15, 0.35, (x, 0, 0.22), MAT["leather"], COL_BODY)
    add_cube(f"Pied_{side}", 1, (x, 0.08, 0.05), MAT["leather_dk"], COL_BODY, scale=(0.18, 0.32, 0.1))
    add_cylinder(f"Boucle_{side}", 0.16, 0.04, (x, 0, 0.3), MAT["gold"], COL_BODY)

# Torse
add_cylinder("Torse", 0.25, 0.7, (0, 0, 1.25), MAT["hood_green"], COL_BODY, vertices=16)

# Ceinture
add_cylinder("Ceinture", 0.29, 0.08, (0, 0, 1.0), MAT["leather"], COL_BODY)
add_cube("Boucle_Ceinture", 1, (0, 0.28, 1.0), MAT["gold"], COL_BODY, scale=(0.1, 0.04, 0.08))

# Bandolière
add_cube("Bandolière", 1, (0.05, 0.24, 1.35), MAT["leather"], COL_BODY,
         scale=(0.06, 0.02, 0.75), rotation=(0, 0, -0.4))

# Médaillons
for i, x in enumerate([-0.12, 0.12]):
    add_cylinder(f"Médaille_{i}", 0.04, 0.015, (x, 0.27, 1.15 - i*0.08),
                 MAT["gold"], COL_BODY, rotation=(math.pi/2, 0, 0))

# ============================================================
# CAPE
# ============================================================
print("🧥 Génération de la cape...")
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.5, depth=1.3,
                                     location=(0, -0.05, 1.1),
                                     end_fill_type='NOTHING')
cape = bpy.context.active_object
cape.name = "Cape"
# Ouvrir la cape à l'avant
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.bisect(plane_co=(0, 0.3, 0), plane_no=(0, 1, 0), clear_inner=True)
bpy.ops.object.mode_set(mode='OBJECT')
cape.data.materials.append(MAT["cape_green"])
link_to(cape, COL_CLOTH)

# Liseré doré de la cape
bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=0.015,
                                  location=(0, -0.05, 0.48))
trim = bpy.context.active_object
trim.name = "Liseré_Cape"
trim.data.materials.append(MAT["gold"])
link_to(trim, COL_CLOTH)

# ============================================================
# BRAS
# ============================================================
print("💪 Génération des bras...")
for side, x in [("L", -0.32), ("R", 0.32)]:
    add_cylinder(f"Bras_{side}", 0.07, 0.55, (x, 0, 1.3), MAT["hood_green"], COL_BODY,
                 rotation=(0, 0.15 if x > 0 else -0.15, 0))
    add_sphere(f"Main_{side}", 0.07, (x * 1.2, 0.05, 1.0), MAT["fur_white"], COL_BODY)
    add_cylinder(f"Brassard_{side}", 0.08, 0.15, (x * 1.1, 0.02, 1.12), MAT["leather"], COL_BODY)

# ============================================================
# TÊTE
# ============================================================
print("🐰 Génération de la tête...")

# Tête
add_sphere("Tête", 0.22, (0, 0, 1.85), MAT["fur_white"], COL_HEAD, scale=(1, 0.9, 0.95))

# Museau
add_sphere("Museau", 0.1, (0, 0.18, 1.80), MAT["fur_white"], COL_HEAD, scale=(1, 0.7, 0.8))

# Nez
add_sphere("Nez", 0.025, (0, 0.27, 1.83), MAT["nose_pink"], COL_HEAD)

# Yeux
for side, x in [("L", -0.09), ("R", 0.09)]:
    add_sphere(f"Œil_{side}", 0.035, (x, 0.18, 1.90), MAT["eye_dark"], COL_HEAD)

# Oreilles
for side, x, tilt in [("L", -0.1, -0.15), ("R", 0.1, 0.15)]:
    # Oreille externe
    bpy.ops.mesh.primitive_cone_add(radius1=0.05, radius2=0.02, depth=0.45,
                                     location=(x, -0.02, 2.15),
                                     rotation=(math.radians(-10), tilt, 0))
    ear = bpy.context.active_object
    ear.name = f"Oreille_{side}"
    ear.data.materials.append(MAT["fur_white"])
    link_to(ear, COL_HEAD)
    # Intérieur rose
    bpy.ops.mesh.primitive_cone_add(radius1=0.03, radius2=0.01, depth=0.4,
                                     location=(x, 0.0, 2.15),
                                     rotation=(math.radians(-10), tilt, 0))
    inner = bpy.context.active_object
    inner.name = f"Oreille_Int_{side}"
    inner.data.materials.append(MAT["fur_pink"])
    link_to(inner, COL_HEAD)

# Capuchon
bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.28,
                                      location=(0, -0.05, 1.90))
hood = bpy.context.active_object
hood.name = "Capuchon"
hood.scale = (1.1, 1, 1.1)
# Couper la partie avant pour laisser voir le visage
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.bisect(plane_co=(0, 0.15, 0), plane_no=(0, 1, 0), clear_inner=True)
bpy.ops.object.mode_set(mode='OBJECT')
hood.data.materials.append(MAT["hood_green"])
link_to(hood, COL_CLOTH)

# Pointe du capuchon
add_cone("Pointe_Capuchon", 0.12, 0.02, 0.25, (0, -0.22, 2.05),
         MAT["hood_green"], COL_CLOTH, rotation=(math.radians(-30), 0, 0))

# Liseré doré du capuchon
bpy.ops.mesh.primitive_torus_add(major_radius=0.24, minor_radius=0.012,
                                  location=(0, 0.15, 1.87),
                                  rotation=(math.pi/2, 0, 0))
hood_trim = bpy.context.active_object
hood_trim.name = "Liseré_Capuchon"
hood_trim.data.materials.append(MAT["gold"])
link_to(hood_trim, COL_CLOTH)

# ============================================================
# QUEUE
# ============================================================
print("🎀 Génération de la queue...")
add_sphere("Queue", 0.12, (0, -0.3, 0.85), MAT["tail"], COL_BODY)

# ============================================================
# CARquois + FLÈCHES
# ============================================================
print("🏹 Génération du carquois...")

quiver_rot = (math.radians(-12), math.radians(17), 0)
add_cylinder("Carquois", 0.08, 0.5, (-0.25, -0.2, 1.4), MAT["leather"], COL_ACC,
             rotation=quiver_rot)
bpy.ops.mesh.primitive_torus_add(major_radius=0.08, minor_radius=0.015,
                                  location=(-0.25, -0.2, 1.65),
                                  rotation=(math.pi/2 + quiver_rot[0], quiver_rot[1], 0))
q_rim = bpy.context.active_object
q_rim.name = "Carquois_Liseré"
q_rim.data.materials.append(MAT["gold"])
link_to(q_rim, COL_ACC)

# Flèches
import random
random.seed(42)
for i in range(4):
    angle = (i / 4) * math.pi * 2
    ax = -0.25 + math.cos(angle) * 0.04
    ay = -0.2 + math.sin(angle) * 0.04
    add_cylinder(f"Flèche_{i}_Tige", 0.008, 0.55, (ax, ay, 1.75),
                 MAT["leather"], COL_ACC)
    add_cone(f"Flèche_{i}_Plume", 0.03, 0.005, 0.1, (ax, ay, 2.0),
             MAT["fur_white"], COL_ACC)

# ============================================================
# ÉPÉE
# ============================================================
print("⚔️ Génération de l'épée...")

sword_rot = (math.radians(12), math.radians(-17), 0)
# Fourreau
add_cylinder("Fourreau", 0.03, 0.6, (0.3, 0.1, 0.75), MAT["leather_dk"], COL_ACC,
             rotation=sword_rot)
# Garde
add_cube("Garde", 1, (0.3, 0.1, 1.08), MAT["gold"], COL_ACC,
         scale=(0.12, 0.04, 0.03), rotation=sword_rot)
# Poignée
add_cylinder("Poignée", 0.02, 0.12, (0.3, 0.1, 1.16), MAT["leather"], COL_ACC,
             rotation=sword_rot)
# Pommeau
add_sphere("Pommeau", 0.03, (0.3, 0.1, 1.24), MAT["gold"], COL_ACC)
# Croix décorative sur le fourreau
add_cube("Croix_V", 1, (0.3, 0.13, 0.85), MAT["gold"], COL_ACC, scale=(0.015, 0.01, 0.1))
add_cube("Croix_H", 1, (0.3, 0.13, 0.87), MAT["gold"], COL_ACC, scale=(0.06, 0.01, 0.015))

# ============================================================
# ARC
# ============================================================
print("🏹 Génération de l'arc...")

# Courbe de l'arc
curve_data = bpy.data.curves.new('Arc_Courbe', type='CURVE')
curve_data.dimensions = '3D'
spline = curve_data.splines.new('BEZIER')
spline.bezier_points.add(4)

points = [
    (0.2, -0.25, 0.8),
    (0.28, -0.25, 1.0),
    (0.3, -0.25, 1.2),
    (0.28, -0.25, 1.4),
    (0.2, -0.25, 1.6),
]
for i, (bp, co) in enumerate(zip(spline.bezier_points, points)):
    bp.co = co
    bp.handle_left_type = 'AUTO'
    bp.handle_right_type = 'AUTO'

arc_obj = bpy.data.objects.new("Arc", curve_data)
COL_ACC.objects.link(arc_obj)
arc_obj.data.materials.append(MAT["leather_dk"])
arc_obj.data.bevel_depth = 0.015
arc_obj.data.bevel_resolution = 2

# Corde de l'arc
cord_data = bpy.data.curves.new('Corde_Courbe', type='CURVE')
cord_data.dimensions = '3D'
cord_spline = cord_data.splines.new('POLY')
cord_spline.points.add(1)
cord_spline.points[0].co = (*points[0], 1)
cord_spline.points[1].co = (*points[-1], 1)
cord_obj = bpy.data.objects.new("Corde_Arc", cord_data)
COL_ACC.objects.link(cord_obj)

# ============================================================
# ORGANISATION FINALE
# ============================================================
print("✨ Organisation finale...")

# Sélecter tout et appliquer les transformations
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)

# Désélectionner
bpy.ops.object.select_all(action='DESELECT')

# Statistiques
total_objects = len(bpy.data.objects)
total_verts = sum(len(o.data.vertices) for o in bpy.data.objects if o.type == 'MESH')
print(f"\n{'='*50}")
print(f"✅ Character généré avec succès !")
print(f"   Objets : {total_objects}")
print(f"   Vertices (mesh) : {total_verts}")
print(f"   Collections : Corps, Tête, Vêtements, Accessoires")
print(f"{'='*50}")
print("\n📋 Prochaines étapes suggérées :")
print("   1. Ajouter une armature (Armature > Human Meta-Rig)")
print("   2. Parent les meshes à l'armature avec weights automatiques")
print("   3. UV Unwrap + texturing ( Substance Painter / Blender )")
print("   4. Export FBX/GLTF pour Unity / Unreal / Godot")
print("   5. Animations avec Mixamo ou manuellement")
