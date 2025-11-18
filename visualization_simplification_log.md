# Visualization Simplification Log

**Date:** 2025-11-16
**Structure:** 2p8n + 430D nucleotide overlay
**Purpose:** Creating Panel 1 for graduate-level presentation

---

## Simplification Steps Taken

### Step 1: Removed HIS 65
- **Reason:** 26+ Å from active site; not involved in depurination mechanism
- **Not mentioned in literature**
- Hidden from display entirely

### Step 2: Trimmed Ribbon Display
- **Visible range:** Residues 78-213 only
- **Hidden below:** Residues 6-77 (below TYR 80-2)
- **Hidden above:** Residues 214-999 (above TRP 211+2)

### Step 3: Set Base Colors
- **RTA cartoon:** Light blue (consistent with other presentation slides)
- **Support residues:** Light blue (PHE 119, GLY 120, ASP 124, ARG 125, ILE 172)

### Step 4: Simplified Support Residues to Ribbon Only
**Hidden as sticks, shown as light blue ribbon:**
- PHE 119, GLY 120, ASP 124, ARG 125, ILE 172
- **Documented in:** `hidden_support_residues.md`
- **Restoration commands available**

### Step 5: Simplified H-bond/Conformational Residues to Dark Blue Ribbon
**CURRENT STATE - Hidden as sticks, shown as dark blue ribbon:**
- VAL 81 (H-bonds to adenine)
- GLY 121 (H-bonds to adenine)
- ASN 122 (conformational gatekeeper)

**Rationale:** Emphasizes the critical π-stacking interaction (TYR 80/123) and catalytic machinery while maintaining structural context

---

## Current Display State

### Sticks (Colored by Element)
**Pi-Stacking Residues:**
- TYR 80 - Divides pockets, π-π stacking
- TYR 123 - π-π stacking, primary anchor

**Catalytic Residues:**
- GLU 177 - Water activator, oxocarbenium stabilizer
- ARG 180 - Protonates adenine N3 (TO BE COLORED PURPLE)
- TRP 211 - Cation-π partner with Arg180

**Ligands:**
- ADE 271 (adenine from 2p8n)
- A:9 (full nucleotide from 430D)

### Dark Blue Ribbon
- VAL 81, GLY 121, ASN 122 (substrate binding, non-π)

### Light Blue Ribbon
- PHE 119, GLY 120, ASP 124, ARG 125, ILE 172 (support)
- Remainder of visible protein (residues 78-213)

---

## Next Steps for Panel 1
- Color ARG 180 purple (presentation standard for arginine)
- Position view for PowerPoint arrow annotation
- Save high-resolution image

---

## Restoration Commands (if needed)

### Restore H-bond residues as sticks:
```bash
select #1:81,121,122
cartoon hide sel
show sel atoms
style sel stick
color sel byelement
~select
```

### Restore support residues as sticks:
```bash
select #1:119,120,124,125,172
show sel atoms
style sel stick
color sel lightblue  # or byelement
~select
```
