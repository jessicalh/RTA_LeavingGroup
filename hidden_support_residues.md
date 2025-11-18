# Support Residues - Hidden as Sticks (Ribbon Only)

**Date:** 2025-11-16
**Purpose:** Simplifying Panel 1 visualization by hiding stick representation of non-key residues

## Residues Hidden (shown as light blue ribbon only)

### PHE 119 - Phenylalanine
- **Original display:** Sticks, colored by element
- **Current display:** Light blue ribbon only
- **Suspected role:** Hydrophobic pocket architecture
- **Status:** Pre-loaded as sticks in 2p8n but function not documented in literature

### GLY 120 - Glycine
- **Original display:** Sticks, colored by element
- **Current display:** Light blue ribbon only
- **Suspected role:** Backbone flexibility for binding pocket
- **Status:** Pre-loaded as sticks in 2p8n but no direct contacts documented

### ASP 124 - Aspartate
- **Original display:** Sticks, colored by element
- **Current display:** Light blue ribbon only
- **Suspected role:** Electrostatic environment or pocket geometry
- **Status:** Pre-loaded as sticks in 2p8n but specific role unclear

### ARG 125 - Arginine
- **Original display:** Sticks, colored by element
- **Current display:** Light blue ribbon only
- **Suspected role:** Electrostatic interactions or pocket definition
- **Status:** Pre-loaded as sticks in 2p8n; distinct from catalytic ARG 180

### ILE 172 - Isoleucine
- **Original display:** Sticks, colored by element
- **Current display:** Light blue ribbon only
- **Suspected role:** Hydrophobic pocket contribution or structural scaffolding
- **Status:** Pre-loaded as sticks in 2p8n but specific role needs characterization

---

## Commands to Restore Stick Representation

```bash
# Show atoms as sticks
select #1:119,120,124,125,172
show sel atoms
style sel stick
color sel byelement  # or lightblue for background color
~select
```

---

## Key Residues Still Displayed as Sticks

**Substrate Binding:**
- TYR 80, VAL 81, GLY 121, ASN 122, TYR 123

**Catalytic:**
- ARG 180 (to be colored purple), GLU 177, TRP 211

**Ligands:**
- ADE 271 (adenine from 2p8n)
- A:9 (full nucleotide from 430D)
