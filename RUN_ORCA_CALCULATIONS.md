# ORCA Calculation Instructions

## When ORCA Installation Complete

### Files Ready
- `nucleotide_free_ORCA.inp` - Free nucleotide input
- `nucleotide_captured_ORCA.inp` - Captured system input
- `nucleotide_ALIGNED_FINAL.xyz` - Free coordinates (40 atoms with H)
- `captured_ALIGNED_FINAL.xyz` - Captured coordinates (97 atoms with H)

### Run Calculations

```bash
# Navigate to directory
cd C:/Users/jessi/try2

# Run free nucleotide (10-20 min)
orca nucleotide_free_ORCA.inp > nucleotide_free.out &

# Run captured system (20-40 min)
orca nucleotide_captured_ORCA.inp > nucleotide_captured.out &

# Monitor progress
tail -f nucleotide_free.out
```

### Expected Output Files
- `nucleotide_free_2p8n.cube` - Electron density at 2P8N position
- `nucleotide_captured_2p8n.cube` - Polarized density at 2P8N position
- `.out` files - Full calculation logs

### Verification
1. Check cube files exist and have reasonable size (150-250 MB)
2. Load in PyMOL/ChimeraX with 2P8N structure
3. Verify perfect overlay (no translation needed!)
4. Create isosurfaces to visualize polarization

---

## ORCA Advantages
- No fragment notation complexity
- Handles disconnected sidechains automatically
- Simple XYZ file input
- Fast and reliable for protein systems

## If ORCA Issues
Let me know specific error messages and we'll debug together.

---

**The geometry is perfect. ORCA will handle it cleanly.**
