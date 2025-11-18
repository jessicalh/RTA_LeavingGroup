# ORCA Setup - Reference for When Installation Completes

**Status:** Installing (hours remaining)
**Version:** Latest from official site
**Purpose:** DFT calculations with aligned 2P8N nucleotide structures

---

## What We Have Ready

### Perfectly Aligned Structures ✅
```
nucleotide_ALIGNED_to_2P8N.pdb       - 22 heavy atoms, RMSD 0.03 Å to 2P8N
nucleotide_ALIGNED_FINAL.xyz         - 40 atoms with H (OpenBabel, pH 7.2)
captured_ALIGNED_FINAL.xyz           - 97 atoms (nucleotide + Tyr80 + Tyr123 + Arg180)
```

### ORCA Input Files ✅
```
nucleotide_free_ORCA.inp             - Free nucleotide calculation
nucleotide_captured_ORCA.inp         - Captured system calculation
```

### Alignment Quality
- Method: Kabsch algorithm (SVD-based optimal fit)
- Matched atoms: 9 adenine ring atoms
- RMSD: 0.0307 Å (N9: 0.025 Å, C4: 0.037 Å, N3: 0.025 Å)
- Result: 2P8N adenine position + 430D ribose-phosphate geometry

---

## ORCA Input File Details

### Free Nucleotide (`nucleotide_free_ORCA.inp`)
```
! B3LYP 6-31G*
! TightSCF

%pal nprocs 16 end
%maxcore 2000

* xyzfile -1 1 nucleotide_ALIGNED_FINAL.xyz

%plots
  dim1 200
  dim2 200
  dim3 200
  Format Cube
  ElDens("nucleotide_free_2p8n.cube");
end
```

**Parameters:**
- Functional: B3LYP
- Basis: 6-31G*
- Charge: -1 (phosphate deprotonated)
- Multiplicity: 1 (singlet)
- Cores: 16
- Memory: 2000 MB per core
- Grid: 200x200x200

### Captured System (`nucleotide_captured_ORCA.inp`)
```
! B3LYP 6-31G*
! TightSCF

%pal nprocs 16 end
%maxcore 2000

* xyzfile 0 1 captured_ALIGNED_FINAL.xyz

%plots
  dim1 200
  dim2 200
  dim3 200
  Format Cube
  ElDens("nucleotide_captured_2p8n.cube");
end
```

**Parameters:**
- Same as free, but charge 0 (nuc -1 + Arg +1)
- 97 atoms total

---

## Running ORCA (When Ready)

### Commands
```bash
cd C:/Users/jessi/try2

# Run both calculations (can run in parallel)
orca nucleotide_free_ORCA.inp > nucleotide_free.out 2>&1 &
orca nucleotide_captured_ORCA.inp > nucleotide_captured.out 2>&1 &

# Monitor progress
tail -f nucleotide_free.out

# Or use ORCA's built-in job management
```

### Expected Runtime
- Free nucleotide (40 atoms): 10-20 minutes
- Captured system (97 atoms): 20-40 minutes
- Total: ~30-60 minutes on 16 cores

### Expected Outputs
```
nucleotide_free_2p8n.cube            - 150-250 MB
nucleotide_captured_2p8n.cube        - 150-250 MB
nucleotide_free.out                  - Full calculation log
nucleotide_captured.out              - Full calculation log
*.gbw files                          - ORCA wave function files
*.prop files                         - Property files
```

---

## Verification Steps

### 1. Check Calculations Completed
```bash
grep "ORCA TERMINATED NORMALLY" nucleotide_free.out
grep "ORCA TERMINATED NORMALLY" nucleotide_captured.out
```

### 2. Verify Cube Files
```bash
ls -lh *_2p8n.cube
head -20 nucleotide_free_2p8n.cube  # Should show grid parameters
```

### 3. Test Alignment in PyMOL/ChimeraX
```python
# PyMOL
load 2p8n
load nucleotide_ALIGNED_to_2P8N.pdb, nuc_ref
load nucleotide_free_2p8n.cube, free_density

# Create isosurface
isosurface free_surf, free_density, 0.02
color cyan, free_surf
set transparency, 0.4, free_surf

# Check: surface should overlay EXACTLY on nucleotide position
```

### 4. Check for Polarization Effect
```python
# Load both cubes
load nucleotide_captured_2p8n.cube, cap_density
isosurface cap_surf, cap_density, 0.02
color orange, cap_surf

# Look for:
# - Depletion at N9-C1' bond region
# - Density toward Tyr rings
# - Asymmetry near Arg180
```

---

## If ORCA Issues Arise

### Common Problems

**1. Memory errors:**
- Reduce `%maxcore` to 1000
- Reduce grid resolution to `dim1 150`

**2. SCF convergence:**
- Add `! SlowConv` keyword
- Try `! KDIIS` or `! SOSCF`

**3. Cube file not generated:**
- Check `.out` file for errors in plots section
- Verify XYZ files have correct format

**4. Wrong charge/multiplicity:**
- ORCA reads from XYZ file header (should be correct)
- Can override in input with `* xyz charge mult` instead of `* xyzfile`

---

## Why ORCA for This Problem

**From research:**
- "Easiest solution" for protein fragments
- Handles disconnected sidechains automatically
- No complex fragment notation required
- Example in manual: protein active site with multiple fragments
- Fast and reliable
- Free for academic use

**Compared to Psi4:**
- Psi4: Fragment auto-detection causes issues with realistic geometry
- ORCA: Treats all atoms as supermolecule unless told otherwise
- ORCA: Simpler input format (just XYZ file + keywords)

---

## Alternative If ORCA Fails

**Plan B options (see separate research document):**
1. Google Colab with GPU-accelerated quantum chemistry
2. PySCF (pure Python, easy install)
3. DFTB+ (fast approximate DFT)
4. Web-based QM services

But ORCA should work fine.

---

## Provenance for Your Presentation

**Geometry:**
- Nucleotide from PDB 430D, aligned to 2P8N using Kabsch algorithm (RMSD 0.03 Å)
- Sidechains from 2P8N crystal structure (Tyr80, Tyr123, Arg180)
- Hydrogens added with OpenBabel at pH 7.2

**DFT Method:**
- Software: ORCA
- Functional: B3LYP
- Basis set: 6-31G*
- Charge states: Free -1, Captured 0
- Protonation: Cytosolic pH 7.2

**Citation:**
- Crystal structure: Carra et al. (2007) BMC Struct Biol 7:72 (PDB: 2P8N)
- DFT software: Neese, F. (2024) ORCA - An ab initio, DFT, and semiempirical package
- Methodology: Standard QM cluster model for active sites

---

## Files to Keep

**For reproducibility:**
```
align_430D_to_2P8N.py               - Alignment script
nucleotide_ALIGNED_to_2P8N.pdb      - Aligned structure
nucleotide_free_ORCA.inp            - ORCA input
nucleotide_captured_ORCA.inp        - ORCA input
nucleotide_ALIGNED_FINAL.xyz        - Coordinates
captured_ALIGNED_FINAL.xyz          - Coordinates
```

**For visualization:**
```
nucleotide_free_2p8n.cube           - Output
nucleotide_captured_2p8n.cube       - Output
2p8n_full.pdb                       - Reference structure
```

---

**When ORCA finishes installing, just run the two `.inp` files and you're done.**

**The hard work (alignment) is complete. ORCA is just the execution tool.**
