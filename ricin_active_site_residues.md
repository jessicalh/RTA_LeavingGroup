# Ricin A Chain Active Site Residues - Complete Reference

**Structure:** PDB 2p8n - Ricin A-chain complexed with adenine
**Date Compiled:** 2025-11-16

---

## Catalytic Residues (Essential for Depurination)

### ARG 180 - Arginine
- **Role:** The "Protonator" - Protonates adenine at N3 position
- **Mechanism:** Arg180-NH3+ donates H+ to adenine N3, making it a good leaving group
- **Criticality:** Essential for catalysis; weakens N-glycosidic bond
- **Interactions:** Forms cation-π interaction with Trp211
- **Literature:** Frankel et al. 1990, Carra et al. 2007
- **Color for visualization:** PURPLE (designated for arginine across presentation)

### GLU 177 - Glutamic Acid
- **Role:** The "Activator" - Activates water molecule
- **Mechanism:** Glu177-COO- acts as base, abstracts H+ from H2O to create OH-
- **Criticality:** Essential; provides transition state stabilization of oxocarbenium ion
- **Note:** Not pre-loaded as sticks in 2p8n (we added it)
- **Literature:** Frankel et al. 1990; stabilizes ribose carbocation

### TRP 211 - Tryptophan
- **Role:** Conformational sensor and Arg180 partner
- **Mechanism:** Forms cation-π interaction with Arg180
- **Function:** Geometry change upon ligand binding; tryptophan fluorescence probe
- **Note:** Not pre-loaded as sticks in 2p8n (we added it)
- **Literature:** Carra et al. 2007 - shows switch from parallel to splayed arrangement

---

## Substrate Binding Residues (Adenine Recognition)

### TYR 80 - Tyrosine
- **Role:** Aromatic stacking; pocket divider
- **Function:** Divides primary and secondary binding pockets
- **Interaction:** Forms Tyr123-Adenine-Tyr80 aromatic sandwich via π-π stacking
- **Conformational:** Undergoes conformational changes upon ligand binding
- **Note:** Less aromatic overlap with adenine than previously thought (Carra 2007)
- **Literature:** Frankel et al. 1990, Jasheway et al. 2011, Kim et al. 2023

### TYR 123 - Tyrosine
- **Role:** Aromatic stacking; primary substrate anchor
- **Interaction:** π-π stacking with adenine base; hydrogen bonding
- **Function:** Captures adenine in specificity pocket
- **Extended stack:** Forms Tyr123-Adenine-Tyr80-Guanine across both pockets
- **Literature:** Frankel et al. 1990, Jasheway et al. 2011, Kim et al. 2023

### VAL 81 - Valine
- **Role:** Hydrogen bond donor to adenine
- **Interaction:** Backbone carbonyl and amide nitrogen form H-bonds with adenine N6 and N1
- **Function:** Substrate capture and positioning
- **Inhibitor design:** Successful inhibitors mimic this interaction with exocyclic amine
- **Literature:** Jasheway et al. 2011, Kim et al. 2023

### GLY 121 - Glycine
- **Role:** Hydrogen bond donor to adenine
- **Interaction:** Backbone carbonyl forms H-bond with adenine N6
- **Function:** Substrate capture
- **Literature:** Kim et al. 2023

---

## Secondary Pocket and Conformational Control

### ASN 122 - Asparagine
- **Role:** "Gatekeeper" to secondary pocket
- **Function:** Undergoes conformational changes; forms H-bond with Tyr80
- **Mechanism:** Position change "opens the gate" to secondary pocket
- **Criticality:** Essential for high inhibitor/substrate binding affinity
- **Literature:** Kim 2022, Kim et al. 2023

### GLY 120 - Glycine
- **Role:** Backbone flexibility
- **Function:** Provides conformational flexibility for binding pocket
- **Note:** Likely structural role; no direct adenine contacts documented

---

## Pocket Architecture and Support Residues

### PHE 119 - Phenylalanine
- **Role:** Hydrophobic pocket architecture
- **Function:** Contributes to binding pocket shape and hydrophobic environment
- **Note:** Pre-loaded as sticks but direct function not extensively documented

### ASP 124 - Aspartate
- **Role:** Electrostatic environment
- **Function:** May contribute to local charge distribution or pocket geometry
- **Note:** Pre-loaded as sticks; specific role needs further investigation

### ARG 125 - Arginine
- **Role:** Electrostatic interactions
- **Function:** Likely contributes to pocket definition or substrate positioning
- **Note:** Pre-loaded as sticks; distinct from catalytic Arg180

### ILE 172 - Isoleucine
- **Role:** Hydrophobic pocket contribution
- **Function:** Contributes to structural scaffolding or pocket shape
- **Note:** Pre-loaded as sticks; specific role needs characterization

### HIS 65 - Histidine
- **Role:** Substrate positioning or pocket architecture
- **Function:** May play role in substrate orientation or local pH environment
- **Note:** Pre-loaded as sticks; specific role requires investigation

---

## Supporting Residues (Not Displayed but Important)

### ASN 78
- **Role:** Secondary pocket interactions
- **Function:** Forms hydrogen bonds with inhibitor phenolic groups
- **Literature:** Kim et al. 2023

### ASN 209
- **Role:** Ligand interaction
- **Function:** CH-π interactions with ligands
- **Literature:** Kim et al. 2023

---

## The Substrate

### ADE 271 - Adenine Ligand
- **Type:** Product of depurination reaction (free adenine base)
- **Binding mode:** Sandwiched between Tyr80 and Tyr123
- **H-bonds:** To Val81 backbone, Gly121 backbone
- **Natural substrate:** Would be attached to ribose sugar and full RNA chain

---

## Visualization Notes

**Currently displayed as sticks (15 total):**
- Protein residues: HIS 65, TYR 80, VAL 81, PHE 119, GLY 120, GLY 121, ASN 122, TYR 123, ASP 124, ARG 125, ILE 172, GLU 177, ARG 180, TRP 211
- Ligand: ADE 271

**Visible range:** Residues 63-213 (active site region ±2 from extremes)

**Color scheme:**
- Arginine (especially Arg180): PURPLE
- Other residues: By element (C=gray, N=blue, O=red, S=yellow)

---

## Key References

1. **Frankel et al. (1990)** - Mol Cell Biol 10(12):6257-6263
   Role of Arg180 and Glu177 in catalysis (landmark mutagenesis study)

2. **Carra et al. (2007)** - BMC Struct Biol 7:72
   Primary paper for 2p8n structure; Arg180-Trp211 cation-π interaction

3. **Jasheway et al. (2011)** - Toxins 3(10):1233-1248
   Structure-based inhibitor design; Tyr80/123 stacking, Val81/Gly121 H-bonds

4. **Kim (2022)** - Biochem Biophys Res Commun
   Conformational changes in Tyr80 and Asn122

5. **Kim et al. (2023)** - J Enzyme Inhib Med Chem
   Comprehensive active site analysis with pterin inhibitor

6. **Kim & Robertus (1992)** - Protein Eng 5(8):775-779
   Early mutagenesis and crystallography study

---

## Mechanistic Summary

**Step 1:** Arg180 protonates adenine N3
**Step 2:** N-glycosidic bond breaks, forming oxocarbenium ion on ribose
**Step 3:** Glu177 stabilizes oxocarbenium ion transition state
**Step 4:** Glu177 activates water (H2O → OH-)
**Step 5:** OH- attacks C1' of ribose
**Step 6:** Free adenine dissociates from active site

**Transition state analog available:** PDB 3HIO (Ho et al. 2009, PNAS)
