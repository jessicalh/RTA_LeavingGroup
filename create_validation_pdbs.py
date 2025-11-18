"""
Create 3 PDB files for visual validation:
1. Full 2P8N protein + hybrid nucleotide (clean - no waters/sulfates)
2. Hybrid nucleotide alone
3. Hybrid nucleotide + Arg180 + Tyr80 + Tyr123 (DFT system)
"""

print("="*60)
print("CREATING VALIDATION PDB FILES")
print("="*60)

# Load 2P8N and hybrid nucleotide
with open('2p8n_full.pdb') as f:
    pdb_2p8n = f.readlines()

with open('nucleotide_HYBRID_2P8N.pdb') as f:
    hybrid_nuc = [l for l in f if l.startswith('ATOM')]

# ================================================================
# PDB 1: Full 2P8N protein + hybrid nucleotide (CLEAN)
# ================================================================

print("\nPDB 1: Full protein + hybrid nucleotide")

# Extract protein only (NO waters, sulfates, or original adenine)
protein_atoms = []
for line in pdb_2p8n:
    if line.startswith('ATOM') and line[17:20].strip() not in ['HOH', 'SO4']:
        protein_atoms.append(line)

# Don't include ADE 271 (we're replacing with hybrid)
protein_atoms = [l for l in protein_atoms if 'ADE' not in l]

with open('VALIDATE_1_protein_with_hybrid.pdb', 'w') as f:
    f.write('REMARK Validation PDB 1: 2P8N protein + hybrid nucleotide\n')
    f.write('REMARK No waters, sulfates, or original adenine\n')
    f.write('REMARK Nucleotide: 2P8N adenine + 430D ribose-phosphate\n')
    f.writelines(protein_atoms)
    f.write('TER\n')
    f.writelines(hybrid_nuc)
    f.write('END\n')

print(f"  Created: VALIDATE_1_protein_with_hybrid.pdb")
print(f"  Protein: {len(protein_atoms)} atoms")
print(f"  Nucleotide: {len(hybrid_nuc)} atoms")

# ================================================================
# PDB 2: Hybrid nucleotide ALONE
# ================================================================

print("\nPDB 2: Hybrid nucleotide alone")

with open('VALIDATE_2_nucleotide_alone.pdb', 'w') as f:
    f.write('REMARK Validation PDB 2: Hybrid nucleotide only\n')
    f.write('REMARK 2P8N adenine (exact) + 430D ribose-phosphate\n')
    f.write('REMARK This is what goes into "free nucleotide" DFT\n')
    f.writelines(hybrid_nuc)
    f.write('END\n')

print(f"  Created: VALIDATE_2_nucleotide_alone.pdb")
print(f"  Atoms: {len(hybrid_nuc)}")

# ================================================================
# PDB 3: Nucleotide + Arg180 + Tyr80 + Tyr123 (DFT system)
# ================================================================

print("\nPDB 3: DFT system (nucleotide + active site residues)")

# Extract exact residues from 2P8N
tyr80_full = [l for l in pdb_2p8n if l.startswith('ATOM') and 'TYR A  80' in l]
tyr123_full = [l for l in pdb_2p8n if l.startswith('ATOM') and 'TYR A 123' in l]
arg180_full = [l for l in pdb_2p8n if l.startswith('ATOM') and 'ARG A 180' in l]

with open('VALIDATE_3_dft_system.pdb', 'w') as f:
    f.write('REMARK Validation PDB 3: DFT calculation system\n')
    f.write('REMARK Hybrid nucleotide + Tyr80 + Tyr123 + Arg180\n')
    f.write('REMARK All positioned EXACTLY as in 2P8N\n')
    f.write('REMARK This is what goes into "captured nucleotide" DFT\n')

    # Write nucleotide first
    f.writelines(hybrid_nuc)
    f.write('TER\n')

    # Write residues
    f.writelines(tyr80_full)
    f.write('TER\n')
    f.writelines(tyr123_full)
    f.write('TER\n')
    f.writelines(arg180_full)
    f.write('END\n')

print(f"  Created: VALIDATE_3_dft_system.pdb")
print(f"  Nucleotide: {len(hybrid_nuc)} atoms")
print(f"  Tyr80: {len(tyr80_full)} atoms")
print(f"  Tyr123: {len(tyr123_full)} atoms")
print(f"  Arg180: {len(arg180_full)} atoms")
print(f"  Total: {len(hybrid_nuc) + len(tyr80_full) + len(tyr123_full) + len(arg180_full)} heavy atoms")

# ================================================================
# VALIDATION CHECKS
# ================================================================

print("\n" + "="*60)
print("VALIDATION CHECKS")
print("="*60)

# Verify Tyr positions relative to nucleotide
import numpy as np

# Get nucleotide adenine center
ade_coords = []
for line in hybrid_nuc:
    name = line[12:16].strip()
    if name in ['N1','C2','N3','C4','C5','C6','N7','C8','N9']:
        x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
        ade_coords.append([x, y, z])

ade_center = np.mean(ade_coords, axis=0)

# Get Tyr ring centers
def get_aromatic_center(residue_lines):
    coords = []
    for line in residue_lines:
        name = line[12:16].strip()
        if name in ['CG','CD1','CD2','CE1','CE2','CZ']:
            x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
            coords.append([x, y, z])
    return np.mean(coords, axis=0) if coords else None

tyr80_center = get_aromatic_center(tyr80_full)
tyr123_center = get_aromatic_center(tyr123_full)

# Get Arg180 NE position (H-bond to adenine N3)
arg_ne = None
for line in arg180_full:
    if ' NE ' in line:
        x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
        arg_ne = np.array([x, y, z])

# Calculate distances
if tyr80_center is not None:
    dist_tyr80 = np.linalg.norm(ade_center - tyr80_center)
    print(f"\nAdenine-Tyr80 distance: {dist_tyr80:.2f} Å")
    if 3.0 < dist_tyr80 < 5.0:
        print("  OK: Pi-stacking range")
    else:
        print("  WARNING: Outside typical pi-stacking range")

if tyr123_center is not None:
    dist_tyr123 = np.linalg.norm(ade_center - tyr123_center)
    print(f"Adenine-Tyr123 distance: {dist_tyr123:.2f} Å")
    if 3.0 < dist_tyr123 < 5.0:
        print("  OK: Pi-stacking range")
    else:
        print("  WARNING: Outside typical pi-stacking range")

if arg_ne is not None:
    # Get N3 from adenine
    n3_pos = None
    for line in hybrid_nuc:
        if ' N3 ' in line:
            x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
            n3_pos = np.array([x, y, z])

    if n3_pos is not None:
        dist_arg = np.linalg.norm(n3_pos - arg_ne)
        print(f"\nN3-Arg180(NE) distance: {dist_arg:.2f} Å")
        if 2.5 < dist_arg < 4.0:
            print("  OK: H-bonding range")
        else:
            print("  WARNING: Outside H-bonding range")

print("\n" + "="*60)
print("VALIDATION PDBs COMPLETE")
print("="*60)
print("\nLoad these in PyMOL to visually verify:")
print("1. VALIDATE_1_protein_with_hybrid.pdb")
print("   - Full context, see how nucleotide fits in binding site")
print("2. VALIDATE_2_nucleotide_alone.pdb")
print("   - Free nucleotide (what goes into DFT calc 1)")
print("3. VALIDATE_3_dft_system.pdb")
print("   - Captured system (what goes into DFT calc 2)")
print("\nCheck that:")
print("  - Tyrosines are 3-4 Å from adenine (pi-stacking)")
print("  - Arg180 is ~3 Å from N3 (H-bonding)")
print("  - No steric clashes")
print("  - Geometry looks reasonable")
print("="*60)
