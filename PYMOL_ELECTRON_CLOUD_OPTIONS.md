# PyMOL Electron Cloud Visualization - Research Summary

**Date:** 2025-11-16
**Question:** Can we show electron clouds/orbitals in PyMOL for the mechanism?

---

## Answer: YES, But Requires Quantum Chemistry Calculation

### **What PyMOL Can Display:**

✅ **Molecular orbitals** (HOMO, LUMO, etc.)
✅ **Electron density** (total density, spin density)
✅ **Electrostatic potential** (ESP surfaces)
✅ **Density difference maps** (polarization effects)

**Method:** Load cube files from QM calculations, display as isosurfaces

---

## The Workflow

### **Step 1: Generate Cube Files (External QM Program)**

**Tools that can generate cube files:**
- **Gaussian** - Industry standard, expensive
- **ORCA** - Free, powerful, good for small molecules
- **Psi4** - Free, Python-based
- **Multiwfn** - Free analyzer, works with various QM outputs

**What to calculate:**
- HOMO/LUMO for adenine (shows π-system)
- Empty p-orbital on C1' carbocation (shows sp² character)
- Electron density difference (substrate vs. polarized state)

**Time estimate:** 30 min - 2 hours depending on molecule size and QM method

---

### **Step 2: Load Cube File in PyMOL**

**Commands:**
```python
# Load the cube file
load adenine_homo.cube

# Create isosurface at contour level 0.02
isosurface homo_pos, adenine_homo, 0.02
isosurface homo_neg, adenine_homo, -0.02

# Color the lobes
color blue, homo_pos     # Positive lobe
color red, homo_neg      # Negative lobe

# Adjust transparency
set transparency, 0.3, homo_*
```

**Result:** 3D lobes showing electron cloud distribution

---

### **Step 3: Display with Molecular Structure**

**Combine structure + orbital:**
```python
# Show molecule as sticks
show sticks, adenine

# Show orbital isosurface overlaid
show surface, homo_pos
show surface, homo_neg

# Result: Electron cloud lobes around molecular structure
```

---

## What We Could Show

### **Option 1: π-System on Adenine (HOMO)**

**What it shows:**
- Electron density above/below aromatic rings
- Shows the π-cloud that interacts with Tyr stacking
- Visualizes where electrons are in the leaving group

**How to get it:**
- QM calculation on adenine
- Generate HOMO cube file
- Display in PyMOL as blue/red lobes

**Pedagogical value:** Shows visually what "π-stacking" means

---

### **Option 2: Empty p-Orbital on C1' Carbocation**

**What it shows:**
- The vacant p-orbital perpendicular to C1' plane
- Shows sp² character visually
- Makes carbocation geometry obvious

**How to get it:**
- QM calculation on ribose carbocation
- Generate LUMO cube file (lowest unoccupied orbital)
- Display as single lobe above C1'

**Pedagogical value:** Shows WHY it's sp² (needs p-orbital for carbocation)

---

### **Option 3: Electron Density Difference Map**

**What it shows:**
- Red: Electron accumulation (where electrons go)
- Blue: Electron depletion (where electrons leave)
- Shows polarization effect visually

**How to get it:**
- QM calculation 1: Free adenine → density1.cube
- QM calculation 2: Adenine with Arg+ nearby → density2.cube
- Subtract: difference = density2 - density1
- Display: Red near N3 (accumulation from Arg polarization), blue near N9 (depletion)

**Pedagogical value:** Directly shows the electron gradient we've been describing

---

## Practical Feasibility

### **If you want to attempt this:**

**Easiest path:**
1. Use **ORCA** (free) or **Psi4** (free)
2. Small molecules only (adenine alone, or ribose carbocation alone)
3. Semi-empirical QM (PM7 or AM1) - very fast (minutes)
4. Generate cube files
5. Load in PyMOL

**Time investment:**
- Learning QM software: 1-2 hours
- Running calculation: 5-30 minutes
- Loading/visualizing in PyMOL: 30 minutes
- **Total: 2-4 hours for first attempt**

**Difficulty:** Moderate - you'd need to learn basic QM input

---

### **Simpler Alternative: Use qc_pymol toolbox**

**What it is:**
- Python package that integrates QM programs with PyMOL
- Can call Psi4 from within PyMOL
- Generates and displays orbitals automatically

**Installation:**
```bash
pip install qc_pymol psikit
```

**Usage in PyMOL:**
```python
from qc_pymol import show_dens, show_mo

# Calculate and show HOMO
show_mo("adenine.mol", orbital="HOMO")

# Shows orbital automatically in PyMOL
```

**Advantage:** Integrated workflow, less manual work

**Disadvantage:** Requires Python environment setup, package installation

---

## My Honest Assessment

**For your deadline (Monday):**

**Pros of adding electron clouds:**
- Visually stunning
- Shows electronic effects directly
- Very sophisticated (graduate-level)
- Unique (no one else will have this)

**Cons:**
- Requires QM calculations (new skill to learn)
- Takes 2-4 hours minimum
- Could fail/not work in time
- Might be overkill for one-minute slide

---

## Recommendation

**Two-track approach:**

**Track A (Safe):**
- Use current two pictures (substrate + carbocation)
- Add PowerPoint arrows showing electron flow (conceptual)
- This works, tells the story, low risk

**Track B (If you want to explore):**
- Over the weekend, try generating one orbital visualization
- HOMO on adenine showing π-system
- If it works: amazing enhancement
- If it doesn't: stick with Track A

**Don't make electron clouds a requirement** - they're a nice-to-have enhancement, not essential for the story.

---

## If You Want to Try (Weekend Exploration)

**I can help you:**
1. Set up ORCA or Psi4 (free QM programs)
2. Write simple input file for adenine HOMO calculation
3. Generate cube file
4. Load and visualize in PyMOL

**Or:**
- Try qc_pymol if Python environment is easy
- Might be fastest route

**But:**
- Don't stress if it doesn't work
- Current pictures + arrows tell the story fine
- Electron clouds are "bonus points" not required

---

**Want to attempt orbital visualization, or focus on polishing the two pictures we have?**
