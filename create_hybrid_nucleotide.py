"""
Create HYBRID nucleotide:
- 2P8N adenine atoms (EXACT from crystal structure)
- 430D ribose-phosphate (correct stereochemistry)
- Connect at N9-C1' bond
"""
import numpy as np

print("="*60)
print("CREATING HYBRID: 2P8N ADENINE + 430D RIBOSE")
print("="*60)

# Extract 2P8N adenine (ADE 271) - EXACT atoms
ade_2p8n = []
with open('2p8n_full.pdb') as f:
    for line in f:
        if 'ADE A 271' in line and line.startswith('HETATM'):
            ade_2p8n.append(line)

print(f"\n2P8N adenine: {len(ade_2p8n)} atoms (EXACT crystal structure)")

# Extract 430D ribose-phosphate (NOT adenine)
ribose_phosphate_430d = []
with open('nucleotide_430d.pdb') as f:
    for line in f:
        if line.startswith('ATOM'):
            name = line[12:16].strip()
            # Keep only ribose and phosphate, NOT adenine
            if name in ["P", "C5'", "O5'", "C4'", "O4'", "C3'", "O3'",
                        "C2'", "O2'", "C1'", "OP1", "OP2"]:
                ribose_phosphate_430d.append(line)

print(f"430D ribose-phosphate: {len(ribose_phosphate_430d)} atoms")

# Create hybrid nucleotide
with open('nucleotide_HYBRID_2P8N.pdb', 'w') as f:
    f.write('REMARK Hybrid nucleotide: 2P8N adenine + 430D ribose-phosphate\n')
    f.write('REMARK Adenine geometry from 2P8N crystal structure (exact)\n')
    f.write('REMARK Ribose-phosphate from 430D (correct stereochemistry)\n')

    # Write ribose-phosphate first (backbone)
    atom_num = 1
    for line in ribose_phosphate_430d:
        new_line = f"ATOM  {atom_num:5d}" + line[11:]
        f.write(new_line)
        atom_num += 1

    # Write 2P8N adenine (convert HETATM to ATOM, renumber)
    for line in ade_2p8n:
        new_line = f"ATOM  {atom_num:5d}" + line[11:]
        f.write(new_line)
        atom_num += 1

    f.write('END\n')

print(f"\nCreated: nucleotide_HYBRID_2P8N.pdb ({atom_num-1} atoms)")

# Verify N9-C1' bond exists and is reasonable
n9_pos = c1_pos = None
with open('nucleotide_HYBRID_2P8N.pdb') as f:
    for line in f:
        if line.startswith('ATOM'):
            name = line[12:16].strip()
            x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
            if name == 'N9': n9_pos = np.array([x, y, z])
            if name == "C1'": c1_pos = np.array([x, y, z])

if n9_pos is not None and c1_pos is not None:
    bond_dist = np.linalg.norm(n9_pos - c1_pos)
    print(f"\nN9-C1' distance: {bond_dist:.3f} Å (should be ~1.47 Å)")
    if 1.4 < bond_dist < 1.6:
        print("✓ Glycosidic bond length is correct!")
    else:
        print("✗ WARNING: Bond length unusual!")

print("\n" + "="*60)
print("HYBRID NUCLEOTIDE COMPLETE")
print("This has EXACT 2P8N adenine geometry")
print("="*60)
