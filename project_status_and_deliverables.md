# Ricin Depurination Presentation - Project Status & Deliverables

**Date:** 2025-11-16
**Working Directory:** C:\Users\jessi\try2\
**Time Constraint:** ONE MINUTE for this slide
**Tool for Chemistry:** ChemDoodle (not ChemSketch)

---

## Current Status: Ready for Panel 1 Image

### What We Have Built (3D Visualization in ChimeraX)

**Structure:** PDB 2p8n (ricin A-chain with adenine) + 430D nucleotide overlay

**Visible elements:**
- **Ribbon:** Residues 78-213 only (light blue for RTA, dark blue for H-bond residues 81/121/122)
- **Sticks (key residues):**
  - TYR 80, TYR 123 (π-stacking, colored by element)
  - GLU 177, ARG 180, TRP 211 (catalytic, by element - **ARG 180 needs to be colored PURPLE**)
  - Adenine ligand + full nucleotide from 430D (both by element)

**Hidden/Simplified:**
- Support residues (PHE 119, GLY 120, ASP 124, ARG 125, ILE 172) - light blue ribbon only
- H-bond residues (VAL 81, GLY 121, ASN 122) - dark blue ribbon only
- Everything outside residues 78-213

**Documentation created:**
- `ricin_active_site_residues.md` - All 14 residues with roles and literature
- `hidden_support_residues.md` - What we simplified and how to restore
- `visualization_simplification_log.md` - Step-by-step simplification process
- `ricin_mechanism_detailed_with_cites.md` - Mechanistic analysis with citations

---

## The Challenge: One-Minute Slide

### Rubric Requirements
- **Time:** Exactly 1 minute (graded)
- **Content:** Show sufficient detail without overwhelming
- **Professionalism:** Polished presentation
- **Authenticity:** "Blood on it" - show you struggled with the chemistry, not glib/pre-packaged

### The Two-Panel Strategy

**Panel 1 (3D Structure - ChimeraX image):**
- Shows WHO is involved (residues + ligand atoms)
- Context: This is the structural setup BEFORE chemistry happens
- You'll add PowerPoint arrows pointing to key players

**Panel 2 (Chemistry - ChemDoodle drawings + text):**
- Shows WHAT happens chemically (bond breaking, carbocation formation, nucleophilic attack)
- You draw the structures showing electron movement, charges, geometry changes
- This is YOUR synthesis work connecting structure to mechanism

---

## Your Intellectual Work (What You Must Do)

### 1. Read the Primary Papers

**Essential reading for defense:**
- **Berti et al. (2000) JACS 122:1609** - DN*AN mechanism from KIEs
- **Ho et al. (2009) PNAS 106:20276** - Leaving group activation (not carbocation stabilization)
- **Frankel et al. (1990) MCB 10:6257** - Arg180 and Glu177 mutagenesis

**Supporting (skim):**
- Chen et al. (1998) - Kinetics, ruled out N7
- Roday et al. (2007) - Glu177 electrostatic role
- Berti et al. (2000) JACS 122:6527 - DNA comparison

### 2. Draw the Chemistry in ChemDoodle

You need to draw **3 structures** showing the transformation:

#### Structure 1: Substrate (Adenosine in RNA)
**SMILES for ChemDoodle:**
```
C1=NC2=C(C(=N1)N)N=CN2C3C(C(C(O3)COP(=O)(O)O)O)O
```

**Key features to show:**
- Adenine base (purine ring system)
- **N9-C1' glycosidic bond** ← THIS BREAKS (mark with X or dashed line)
- Ribose sugar (5-membered ring with O)
- 2'-OH group (important for context)
- 5'-phosphate

**Labels needed:**
- N3 (where Arg180 polarizes)
- N9 (leaving group)
- C1' (future carbocation site)

#### Structure 2: Oxocarbenium Ion Intermediate
**SMILES for ChemDoodle (two separate molecules now):**
```
C1=NC2=C(C(=N1)N)N=CN2
```
(Adenine alone)

```
[C@H]1([C@@H]([C@H](O1)COP(=O)(O)O)O)O
```
(Ribose - **you need to add + charge on C1' manually**)

**Key features to show:**
- N9-C1' bond is **GONE** (molecules separated)
- C1' has **positive charge (+)**
- C1' geometry changes: sp³ (tetrahedral) → **sp² (trigonal planar)**
- Adenine may be protonated at N3 (add H+ if you want to show this)
- Show Glu177 COO⁻ nearby (electrostatic stabilization)

**Critical geometry:**
- C1' becomes **FLAT** (120° bond angles, not tetrahedral 109.5°)
- This is key evidence from KIE (1'-³H = 1.163 shows rehybridization)

#### Structure 3: Product (Depurinated ribose)
**SMILES for ChemDoodle:**
```
C1=NC2=C(C(=N1)N)N=CN2
```
(Adenine, still separate)

```
OC1OC(COP(=O)(O)O)C(O)C1O
```
(Ribose with OH at C1')

**Key features to show:**
- OH group now bonded to C1' (where adenine was)
- C1' back to sp³ tetrahedral geometry
- Positive charge gone (neutralized by OH⁻)

**Arrow from Structure 2 → 3:**
- Show OH⁻ attacking C1' with curved arrow
- Nucleophilic attack from lone pair on O

---

## Drawing Instructions for ChemDoodle

### What to emphasize with arrows/annotations:

**Substrate → Intermediate:**
1. Curved arrow from N9-C1' bond breaking
2. Note "Leaving group activation" (Arg180 + π-stacking)
3. Show + charge appearing on C1'
4. Show geometry flattening at C1'

**Intermediate → Product:**
1. Curved arrow from OH⁻ lone pair to C1'⁺
2. Note "Glu177 activates H₂O → OH⁻"
3. Show + charge disappearing
4. Show C1' returning to tetrahedral

### Chemical accuracy checklist:
- [ ] N9-C1' bond clearly broken in intermediate
- [ ] + charge explicitly shown on C1'
- [ ] C1' geometry change visible (flat in intermediate)
- [ ] Curved arrows show electron movement (not just motion)
- [ ] OH⁻ has negative charge before attack
- [ ] All atoms properly connected (no floating bonds)

---

## Contextualizing Carbocations in Biochemistry

### Where else do we see oxocarbenium ions?

**You should mention (briefly) that these are important in:**

1. **Glycosidase enzymes** - Enzyme families GH1, GH2, etc.
   - Some use oxocarbenium-like transition states
   - Similar leaving group activation strategies

2. **DNA repair enzymes** - Base excision repair
   - DNA glycosylases remove damaged bases
   - Related mechanisms to ricin

3. **Sialidases/neuraminidases** - Influenza neuraminidase
   - Transition state analog inhibitors (like Tamiflu) mimic oxocarbenium ion
   - Same drug design strategy as ricin inhibitors

**Key point for your presentation:**
"Oxocarbenium ions are common intermediates in glycosidic bond hydrolysis throughout biology. The DN*AN mechanism ricin uses - where leaving group activation drives the reaction rather than carbocation stabilization - represents one mechanistic strategy among several employed by N-glycosidases."

**If asked why this matters:**
- Drug design: Transition state analogs make tight-binding inhibitors
- Ho 2009 showed ricin has LESS carbocation stabilization than expected
- This informs how we design ricin antidotes vs other glycosidases

---

## One-Minute Presentation Strategy

### Timing breakdown (practice with timer!):
- **0:00-0:15** - Panel 1: "Here's the active site setup" (point to key residues)
- **0:15-0:45** - Panel 2: Walk through chemistry (substrate → intermediate → product)
- **0:45-1:00** - Conclusion: "DN*AN mechanism, leaving group activation drives it"

### What to SAY (draft script):

**Panel 1 (pointing at structure):**
"The ricin active site positions adenine between Tyr80 and Tyr123 in a π-stacking sandwich. Arg180 polarizes the adenine base while Glu177 is positioned to activate water. This structural arrangement sets up the catalytic mechanism."

**Panel 2 (pointing at chemical structures):**
"The reaction proceeds through a DN-star-AN mechanism. First, the N9-C1' glycosidic bond breaks, forming an oxocarbenium ion intermediate with a measurable lifetime - proven by kinetic isotope effects showing C1' rehybridization. Leaving group activation by the π-stacking network and Arg180 drives this step. Glu177 then activates water to generate hydroxide, which attacks the carbocation, completing depurination."

**Conclusion:**
"This mechanism differs from expectations - Ho 2009 showed minimal carbocation stabilization. Instead, leaving group activation is the primary catalytic force."

**Total: ~55 seconds - leaves buffer for breath/transitions**

---

## Next Steps (In Order)

### Immediate (ChimeraX):
1. [ ] Color ARG 180 purple
2. [ ] Position view for optimal Panel 1 angle
3. [ ] Save high-resolution image (3840x2160 recommended)

### Chemical Drawing (ChemDoodle):
1. [ ] Draw substrate structure (SMILES above)
2. [ ] Draw oxocarbenium intermediate (add + on C1', show geometry change)
3. [ ] Draw product structure
4. [ ] Add curved arrows showing electron movement
5. [ ] Label key atoms (N3, N9, C1')
6. [ ] Annotate with residue names (Arg180, Tyr80/123, Glu177)

### PowerPoint Assembly:
1. [ ] Import ChimeraX image as Panel 1
2. [ ] Add arrows pointing to: Arg180, Tyr80/123, Glu177, adenine, N9-C1' bond
3. [ ] Import ChemDoodle drawings as Panel 2
4. [ ] Add mechanism text (use revised version from detailed doc)
5. [ ] Practice timing (MUST be ≤60 seconds)

### Defense Preparation:
1. [ ] Read Berti 2000 (JACS 122:1609) - understand KIE evidence
2. [ ] Read Ho 2009 (PNAS 106:20276) - leaving group activation
3. [ ] Prepare for "How do you know?" questions → cite specific KIE values
4. [ ] Prepare for "What's uncertain?" → use uncertainties list from detailed doc

---

## Files in Working Directory

**Documentation:**
- `ricin_active_site_residues.md` - Complete residue reference
- `ricin_mechanism_detailed_with_cites.md` - Step-by-step mechanism with citations
- `hidden_support_residues.md` - Simplified residues (can restore if needed)
- `visualization_simplification_log.md` - What we did to ChimeraX view
- `project_status_and_deliverables.md` - THIS FILE

**Zotero Library Contents:**
- 11 papers total added
- 5 mechanistic papers (Berti, Ho, Frankel, Chen, Roday)
- 6 structural papers (Carra, Kim, Jasheway, etc.)

---

## The "Blood on It" Factor

**What makes this authentic:**

1. **You drew the chemistry yourself** - Not a copied mechanism from a textbook
2. **You can explain the KIE evidence** - Not just saying "studies show"
3. **You acknowledge uncertainties** - "Exact protonation state isn't resolved"
4. **You connect 3D structure to 2D chemistry** - This is synthesis work
5. **Your 10-year-old organic chemistry shows** - You're relearning alongside explaining

**What NOT to do (too slick):**
- ❌ Perfect textbook-style mechanism diagrams
- ❌ Claiming to understand everything perfectly
- ❌ Glossing over the "leaving group activation" insight
- ❌ Not mentioning the surprising LACK of carbocation stabilization

**What TO do (appropriate struggle):**
- ✅ Hand-drawn feeling arrows (even if digital)
- ✅ "The KIE data suggest..." not "The mechanism IS..."
- ✅ Cite specific papers when making claims
- ✅ Show you read the primary literature (not just reviews)

---

## Key Concepts You MUST Understand

### DN*AN Mechanism:
- **D** = bond breaks first (dissociative)
- **N** = to form nucleophile
- **\*** = discrete intermediate (not transition state)
- **A** = nucleophile attacks (associative)
- **N** = from nucleophile

**Evidence:** Small 1'-¹⁴C KIE (1.015) - if concerted, would be larger

### Leaving Group Activation:
- π-stacking + Arg180 polarization make adenine WANT to leave
- This drives reaction FORWARD despite unstable carbocation
- Ho 2009: This is MORE important than carbocation stabilization

### Kinetic Isotope Effects (KIEs):
- 1'-³H = 1.163 (LARGE) → C1' rehybridizes (sp³ → sp²)
- 2'-³H = 1.012 (SMALL) → 2'-OH not involved
- 1'-¹⁴C = 1.015 (SMALL) → stepwise, not concerted

---

## If You Get Stuck

**During drawing:**
- SMILES strings above should import correctly into ChemDoodle
- Manually add + charge to C1' in intermediate
- Change C1' to planar (sp²) geometry in intermediate

**During defense:**
- "The literature suggests..." (not "it definitely is...")
- Cite paper + year when challenged
- "That's a great question - the 2007 paper addresses that..."

**If completely lost:**
- Berti 2000 Figure 5 shows the transition state structure (use as guide)
- Ho 2009 Figure 3 shows the active site setup
- Your detailed mechanism doc has the defense roadmap

---

You've got this. The hard part (the intellectual synthesis) is exactly what they want to see you struggle with. The scaffolding I've provided just gets you to the starting line faster.
