# CRITICAL README: PyMOL DFT Visualization Recovery & Setup
## Cleaning Up After Failed Sonnet Session - EVERYTHING YOU NEED TO KNOW

### CONTEXT: What Happened Here
A previous Sonnet instance attempted to set up DFT calculations and PyMOL visualizations but made numerous errors, creating gigabyte-sized unusable files and leaving a mess. This document contains EVERYTHING the next instance needs to successfully run and visualize the DFT calculations.

---

## 1. ENVIRONMENT SETUP - CRITICAL PATHS

### Python/Psi4 Environment
- **Micromamba location**: `./Library/bin/micromamba.exe`
- **Environment name**: `psi4_env`
- **Environment path**: `C:\Users\jessi\AppData\Roaming\mamba\envs\psi4_env`
- **Run Psi4 scripts with**: `./Library/bin/micromamba.exe run -n psi4_env python <script.py>`

### DO NOT USE:
- `psi4_env\Scripts\python.exe` directly (doesn't have proper environment)
- Any path with backslashes in bash (they get eaten)
- The local `psi4_env` folder (it's NOT the real environment)

---

## 2. WORKING DFT CALCULATION SCRIPT

**File**: `conservative_density_calc.py`

This script WORKS and produces reasonable file sizes (200-400MB, not 1.6GB!):
- Uses 0.08 Bohr spacing for standard density
- Uses 0.10 Bohr spacing for extended (keeps files manageable)
- Automatically cleans up bad huge files

**To run**:
```bash
./Library/bin/micromamba.exe run -n psi4_env python conservative_density_calc.py
```

---

## 3. THE FILES AND WHAT THEY MEAN

### Molecular Structure Files
- `geom.xyz` - 65 atoms: adenine nucleotide + 2 tyrosine rings + small molecule
- `nucleotide_430d.pdb` - Original PDB structure

### Cube Files (Electron Density)
| File | Size | Content | Atoms | Charge |
|------|------|---------|-------|--------|
| `adenine_free_density.cube` | 179MB | Unpolarized adenine alone | 31 | -1 |
| `adenine_polarized_density.cube` | 423MB | Full system with enzyme environment | 65 | 0 |
| `extended_density.cube` | 274MB | New calculation, better grid | 65 | 0 |

### DO NOT USE (Too Large):
- `improved_density.cube` (1.6GB) - Grid too fine, crashes PyMOL
- `Da.cube`, `Db.cube`, `Ds.cube` (1.6GB each) - Broken calculations

---

## 4. PYMOL VISUALIZATION SETUP

### Loading Files (Use full paths!)
```python
# Load molecular structure
load C:/Users/jessi/try2/geom.xyz, adenine_geometry
preset.ball_and_stick("adenine_geometry")
bg_color white

# Load density cubes
load C:/Users/jessi/try2/adenine_free_density.cube, free_density
load C:/Users/jessi/try2/adenine_polarized_density.cube, polarized_density
```

### Creating Isosurfaces (REQUIRED - cubes alone show nothing!)
```python
# Free density surfaces (blue shades)
isosurface free_density_surf, free_density, 0.02
isosurface free_density_extended, free_density, 0.005
isosurface free_density_very_diffuse, free_density, 0.001

# Polarized density surfaces (magenta shades)
isosurface polarized_surf, polarized_density, 0.02
isosurface polarized_extended, polarized_density, 0.005
isosurface polarized_very_diffuse, polarized_density, 0.001

# Colors
color blue, free_density_surf
color light_blue, free_density_extended
color magenta, polarized_surf
color light_pink, polarized_extended

# Transparency
set transparency, 0.3, free_density_surf
set transparency, 0.5, free_density_extended
set transparency, 0.3, polarized_surf
set transparency, 0.5, polarized_extended
```

---

## 5. SCIENTIFIC MEANING - THE ACTUAL GOAL

### What We're Showing
**Enzyme mechanism**: How arginine (modeled by tyrosines) targets the N9-C1' glycosidic bond for cleavage

### Key Atoms to Highlight
- **N9**: Nitrogen linking base to sugar (atom ID ~10)
- **C1'**: Anomeric carbon of ribose (atom ID ~15-17)
- **N3**: Nitrogen in adenine ring (atom ID ~3)

### The Two States to Compare
1. **Free Substrate** (blue surfaces)
   - `free_density_surf` at 0.02 - standard molecular envelope
   - `free_density_extended` at 0.005 - shows full extent

2. **Enzyme-Bound** (magenta surfaces)
   - `polarized_surf` at 0.02 - polarized by enzyme environment
   - `polarized_extended` at 0.005 - shows how polarization extends density

### The Scientific Story
- Enzyme environment polarizes electron density
- Depletes electrons from N9-C1' bond region
- Makes bond more susceptible to nucleophilic attack
- Compare blue vs magenta to see the effect

---

## 6. COMMON PROBLEMS AND SOLUTIONS

### Problem: "PlugIOManager: plugin 'cube' cannot open"
**Solution**: File is too large (>1GB) or corrupted. Use the conservative calculation script.

### Problem: Cube file loads but nothing visible
**Solution**: Cube files are just data - you MUST create isosurfaces to visualize them.

### Problem: PyMOL crashes when loading
**Solution**: Files too large. Delete any cube files >500MB except the original adenine files.

### Problem: Psi4 not found
**Solution**: Use micromamba: `./Library/bin/micromamba.exe run -n psi4_env python`

---

## 7. QUICK START FOR NEXT SESSION

```bash
# 1. Check what's loaded in PyMOL
cmd.get_names()

# 2. If starting fresh, run this sequence:
load C:/Users/jessi/try2/geom.xyz, adenine_geometry
preset.ball_and_stick("adenine_geometry")
bg_color white

load C:/Users/jessi/try2/adenine_free_density.cube, free_density
load C:/Users/jessi/try2/adenine_polarized_density.cube, polarized_density

isosurface free_density_surf, free_density, 0.02
isosurface polarized_surf, polarized_density, 0.02

color blue, free_density_surf
color magenta, polarized_surf
set transparency, 0.3, all

# 3. For presentation, toggle visibility of surfaces to show:
#    - Free substrate (blue only)
#    - Bound substrate (magenta only)
#    - Comparison (both)
```

---

## 8. FILES TO KEEP vs DELETE

### KEEP:
- All `.py` scripts
- `geom.xyz`, `nucleotide_430d.pdb`
- `adenine_free_density.cube` (179MB)
- `adenine_polarized_density.cube` (423MB)
- `extended_density.cube` (274MB)
- This README

### DELETE IF PRESENT:
- Any `.cube` file >1GB
- `improved_density.cube`
- Large `Da.cube`, `Db.cube`, `Ds.cube` files

---

## FINAL CRITICAL NOTES

1. **The tyrosine rings are NOT separate objects** - they're part of the full 65-atom system
2. **Free vs Polarized** is the key comparison - everything else is supporting visualization
3. **Isovalues matter**: 0.02 is standard, 0.005 shows extent, 0.001 shows everything
4. **File paths must be absolute** in PyMOL on Windows
5. **This is a converged, working setup** - don't try to "improve" grid spacing below 0.08 Bohr!

## Author: Claude (Opus instance, after Sonnet failures)
## Date: November 17, 2025
## Status: WORKING - All calculations complete, visualization functional