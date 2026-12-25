# 🐰 Lapin Rogue — Kit Character 3D

Kit complet pour transformer le concept art en asset 3D exploitable :
visualisation web interactive + base Blender pour animation/game dev.

## 📦 Contenu

```
rabbit-character/
├── web/
│   └── index.html          # Démo 3D interactive (Three.js, zero setup)
└── blender/
    └── generate_rabbit.py  # Script Blender : génère la base du character
```

## 🌐 Démo Web 3D

Ouvrez `web/index.html` dans un navigateur moderne (Chrome, Firefox, Edge).
Aucune installation requise — Three.js est chargé via CDN.

**Contrôles :**
| Action | Contrôlle |
|--------|-----------|
| Glisser souris | Rotater la caméra |
| Molette | Zoom |
| `G` | Afficher/masquer la grille |
| `R` | Reset la vue |

La démo inclut un model low-poly stylisé : oreilles, capuchon vert,
cape, carquois avec flèches, épée, arc et queue duveteuse.

## 🧊 Blender

### Générer la base

1. Ouvrez Blender (3.6+ / 4.x)
2. Allez dans l'onglet **Scripting**
3. Ouvrez `blender/generate_rabbit.py`
4. Cliquez **Run Script** (ou `Alt+P`)

Ou en ligne de commande :
```bash
blender --background --python generate_rabbit.py
```

### Ce que le script génère

- **Collections organisées** : Corps, Tête, Vêtements, Accessoires
- **Meshes de base** : corps, tête, oreilles, capuchon, cape, bras, jambes
- **Accessoires** : carquois + 4 flèches, épée avec fourreau, arc avec corde
- **Matériaux PBR** : 12 materials (fourrure, cuir, or, métal, etc.)
- **Environ ~500 vertices** — light, parfait pour du mobile/indie

### Pipeline recommandé (game dev)

```
1. BASE MESH          → Script Blender (ce repo)
2. RETOPOLOGY         → Quad Remesher / Instant Meshes
3. UV UNWRAP          → Blender UV Editor
4. TEXTURING          → Substance Painter / Blender
5. RIGGING            → Rigify (meta-rig humanoid) + ajustements oreilles/queue
6. WEIGHT PAINT       → Blender Weight Paint
7. ANIMATIONS         → Mixamo (auto) ou Animation Workspace (custom)
8. EXPORT             → FBX (Unity/Unreal) ou GLTF (Godot/web)
9. ENGINE             → Unity / Unreal / Godot / Three.js
```

### Outils recommandés

| Besoin | Outil |
|--------|-------|
| Sculpting détaillé | Blender Sculpt / ZBrush |
| Rigging auto | Rigify + Rigging 5 | 
| Animations lib | Mixamo, Motion.io |
| Texturing PBR | Substance Painter, Quixel |
| Optimization | Simplygon, Mesh simplifier |

## 🎨 Palette couleurs

| Élément | Hex |
|---------|-----|
| Fourrure blanche | `#F5F0E8` |
| Intérieur oreille | `#E8B4B8` |
| Capuchon vert | `#2D4A3E` |
| Cape verte | `#1E3A2E` |
| Or | `#D4AF37` |
| Cuir | `#5A3A22` |
| Cuir foncé | `#3A2818` |

## 📄 Licence

Usage libre pour vos projets perso et commerciaux.
