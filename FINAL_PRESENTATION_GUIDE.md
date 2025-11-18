# Ricin Depurination Mechanism - Complete Presentation Guide

**Date Created:** 2025-11-16
**For Presentation:** [Your date]
**Time Limit:** ONE MINUTE (graded)
**Working Directory:** C:\Users\jessi\try2\

---

## What You're Presenting

**Slide Focus:** The DN*AN mechanism of ricin-catalyzed depurination, emphasizing the Berti et al. (2000) kinetic isotope effect work that proved the stepwise mechanism with carbocation intermediate.

**Approach:** Report primary literature (Berti 2000) + connect to 3D structure

**Two Panels:**
- **Panel 1:** ChimeraX structure showing active site players (WHERE the chemistry happens)
- **Panel 2:** Berti et al.'s transition state figure + KIE explanation (WHAT happens and HOW we know)

---

## Panel 1: 3D Structure (ChimeraX) - ALMOST READY

### Current Status

**Structure loaded:**
- PDB 2p8n (ricin A-chain with adenine ligand)
- PDB 430D nucleotide A:9 (full adenosine with ribose + phosphate) aligned over 2p8n adenine

**What's visible:**
- **Ribbon:** Light blue (residues 78-213 only)
  - Dark blue ribbon for VAL 81, GLY 121, ASN 122
- **Sticks (colored by element):**
  - TYR 80, TYR 123 (π-stacking residues)
  - GLU 177, ARG 180, TRP 211 (catalytic residues)
  - Adenine ligand (ADE 271) + full nucleotide from 430D

**What's hidden:**
- Support residues as sticks (PHE 119, GLY 120, ASP 124, ARG 125, ILE 172) - now light blue ribbon only
- All protein outside residues 78-213

### Final Steps to Complete Panel 1

**1. Color ARG 180 purple (presentation standard):**
```bash
color #1:180 purple
```

**2. Position the view:**
- Center on the active site
- Show clear view of:
  - Tyr80/123 sandwiching adenine
  - Arg180 near adenine
  - Glu177 position
  - N9-C1' glycosidic bond on the nucleotide

**3. Save high-resolution image:**
```bash
# In ChimeraX
set_view [position you like]
save [path]\panel1_ricin_active_site.png width 3840 height 2160 supersample 3
```

**Recommended image settings:**
- Width: 3840 pixels (4K)
- Height: 2160 pixels
- Supersample: 3 (antialiasing)
- Transparent background: FALSE (unless you want to overlay in PowerPoint)

### What to Annotate in PowerPoint (After Importing Image)

**Add arrows/labels pointing to:**

1. **TYR 80 & TYR 123** → "π-stacking sandwich"
2. **ARG 180** (purple) → "Polarizes adenine, leaving group activation"
3. **GLU 177** → "Electrostatic stabilization + general base"
4. **N9-C1' bond** (on nucleotide) → "Glycosidic bond (cleaves here)"
5. **Adenine ring** → "Substrate (becomes leaving group)"

**Optional measurements to add:**
- Distance from Arg180 to adenine N3: ~3-4 Å
- Distance from Glu177 to C1': ~3-4 Å
- Show constrained binding pocket

---

## Panel 2: Berti et al. Methodology & Results

### The Primary Paper (READ THIS)

**Full Citation:**
Berti, P.J., Chen, X.-Y., Schramm, V.L. (2000). "Ricin A-Chain: Kinetic Isotope Effects and Transition State Structure with Stem-Loop RNA." *Journal of the American Chemical Society*, 122(8):1609-1617. DOI: 10.1021/ja992750i

**Already in your Zotero:** Item key CZJFJBMT in "Incoming" collection

**Where to get it:**
- Your university library access to JACS
- Direct link: https://pubs.acs.org/doi/10.1021/ja992750i
- Contact library if needed (same-day service usually)

### What to Extract from the Paper

**Figure to use:**
- **Figure 5 or Figure 6** (whichever shows the transition state structure derived from KIEs)
- Shows bond orders, geometry, atom positions at transition state
- This is what you'll present as Panel 2A

**Table/Data to reference:**
The key KIE values that prove the mechanism:

| Isotope Label | KIE Value | What It Tells Us |
|---|---|---|
| 1'-³H | 1.163 ± 0.009 | **LARGE** - C1' undergoes major rehybridization (sp³ → sp²) |
| 1'-¹⁴C | 1.015 ± 0.001 | **SMALL** - Stepwise mechanism (not concerted) |
| 9-¹⁵N | 1.016 ± 0.005 | **SMALL** - Leaving group (adenine) |
| 2'-³H | 1.012 ± 0.005 | **SMALL** - 2'-OH not involved in mechanism |
| 7-¹⁵N | 0.981 ± 0.008 | **INVERSE** - N7 not protonated |

### How to Present This (Your One-Minute Script)

**Opening (5-10 seconds) - Point to Panel 1:**
"The ricin active site positions adenine between Tyr80 and Tyr123 in a π-stacking sandwich, with Arg180 positioned to polarize the base and Glu177 ready to activate water."

**Core (30-40 seconds) - Point to Panel 2:**
"Berti and colleagues determined the mechanism using kinetic isotope effects. They synthesized RNA substrates with heavy isotopes at specific positions and measured how this affected reaction rate. The large tritium KIE at C1' - 1.163 - indicates significant rehybridization from tetrahedral to planar geometry, consistent with carbocation formation. Critically, the small carbon-14 KIE at C1' - only 1.015 - proves the mechanism is stepwise, not concerted. If bond breaking and water attack happened simultaneously, this value would be much larger. These data establish a DN-star-AN mechanism: the N9-C1' bond breaks first, forming a discrete oxocarbenium ion intermediate that exists for about a picosecond before water attack."

**Connection (10-15 seconds) - Gesture between panels:**
"This mechanism is enabled by the active site architecture. The π-stacking network and Arg180 make adenine such a favorable leaving group that the unstable carbocation forms despite minimal active site stabilization - a finding that surprised the field when Ho and colleagues confirmed it in 2009."

**Total: ~55 seconds (leaves buffer)**

### Alternative Simpler Version (If 55 seconds is too tight)

**Opening (5 seconds):**
"The ricin active site is shown here with key catalytic residues."

**Core (40 seconds):**
"Berti and colleagues used kinetic isotope effects to determine the mechanism. By measuring how heavy isotopes affect reaction rate, they could deduce which atoms move during catalysis. The key finding is this large tritium KIE at C1' [point] - 1.163 - which proves the carbon rehybridizes to sp² planar geometry. Combined with the small carbon-14 KIE - 1.015 - this establishes a stepwise DN-star-AN mechanism where the glycosidic bond breaks first, forming a carbocation intermediate, before water attacks. The leaving group activation from the π-stacking network drives this unusual mechanism."

**Conclusion (10 seconds):**
"This work defined the ricin catalytic mechanism and guides current antitoxin development."

**Total: ~55 seconds**

---

## Understanding the Chemistry (For Your Defense)

### DN*AN Mechanism Explained

**What the notation means:**
- **D** = Dissociative (bond breaks first)
- **N** = to Nucleophilic species (generates nucleophile)
- **\*** = **Discrete intermediate** (not just transition state - this is key!)
- **A** = Associative (nucleophile attacks)
- **N** = from Nucleophile

**Step-by-step:**
1. N9-C1' bond breaks → adenine leaves (**D**)
2. C1' becomes carbocation, Glu177 activates water → OH⁻ forms (**N**)
3. Carbocation exists as intermediate for ≥10⁻¹² seconds (**\***)
4. OH⁻ attacks C1' (**AN**)

**Contrast with SN2 (concerted):**
- SN2: bond breaking and bond forming happen simultaneously
- DN*AN: bond breaking happens FIRST, then bond forming
- Evidence: small 1'-¹⁴C KIE proves stepwise

### The Carbocation Intermediate (Spatial & Kinetic Reality)

**Where is it physically?**
- **Still in the active site** - same position where substrate was
- **Between Tyr80 and Tyr123** - π-stacking sandwich remains
- **Near Glu177 COO⁻** - weak electrostatic stabilization (~3-4 Å)
- **With adenine nearby** - hasn't diffused away yet (5-8 Å)
- **In equilibrium:** Substrate ⟷ Carbocation·Adenine complex ⟷ Product

**What's happening during those picoseconds?**
1. C1' is vibrating in sp² planar geometry
2. Adenine is tumbling in secondary binding pocket
3. Glu177 is orienting toward positive C1'
4. Water is being activated by Glu177 (H₂O → OH⁻)
5. OH⁻ is positioning for attack

**Why does it last "so long" (10⁻¹² s)?**
- Free carbocation in water: ~10⁻¹⁵ seconds (collapses immediately)
- In ricin active site: ≥10⁻¹² seconds (1000x longer!)
- **Reasons:**
  1. Weak electrostatic stabilization from Glu177 COO⁻
  2. Geometric constraints - water can't attack from random angles
  3. Protein structure holds everything in place

**How does this fit with turnover rate?**
- Overall turnover: 219 reactions/minute = 3.65 s⁻¹ = 0.27 seconds per cycle
- Carbocation exists: ~10⁻¹² seconds (one trillionth of that!)
- **The chemistry is FAST** - rate limited by:
  - Substrate binding (diffusion)
  - Conformational changes (protein movements)
  - Product release (getting RNA out)
- Bond cleavage is **partially rate-limiting** (detected by KIE), but not the slowest step

### Why This Mechanism is Special (Ho 2009 Finding)

**Most glycosidases with oxocarbenium intermediates:**
- Evolved to STABILIZE the carbocation strongly
- Active site geometry, charge distribution optimized
- Like a perfect cradle for unstable intermediate

**Ricin (surprisingly):**
- Does NOT stabilize carbocation much ("remarkable lack" - Ho 2009)
- Instead invests in **leaving group activation**
  - π-stacking (Tyr80/123)
  - Arg180 polarization
- Makes adenine SO ready to leave that carbocation forms anyway

**Implication:**
- Traditional drug design: mimic carbocation (like Tamiflu for flu neuraminidase)
- For ricin: might need to target leaving group activation instead
- This is why understanding mechanism matters for antitoxin development

### Biological Context: Carbocations Elsewhere

**Other enzymes using oxocarbenium ions:**

1. **Glycosidases (sugar-cleaving enzymes):**
   - Lysozyme (egg white) - cleaves bacterial cell walls
   - Uses oxocarbenium ion, Glu stabilizes it

2. **DNA glycosylases (DNA repair):**
   - AAG (alkyladenine DNA glycosylase) - removes damaged purines from DNA
   - Similar mechanism to ricin (removes bases from nucleic acid)

3. **Viral neuraminidases:**
   - Influenza neuraminidase - cleaves sialic acid
   - Transition state mimics (Tamiflu, Relenza) are oxocarbenium analogs
   - Bind 1000x tighter than substrate

**Why carbocations are rare in biochemistry:**
- Very unstable (electron-deficient)
- Cells full of water (nucleophile everywhere)
- High energy to form
- Enzymes only use them when leaving group activation is favorable

---

## Questions You Might Get (Defense Prep)

### About the Mechanism

**Q: How do you know it's stepwise and not concerted?**
**A:** The small 1'-¹⁴C KIE of 1.015. In a concerted mechanism where bond breaking and forming happen simultaneously, this isotope effect would be much larger because C1' would undergo major bonding changes in the transition state. The small value means C1' bonding is similar in ground state and transition state - it's already a carbocation when water attacks. (Cite: Berti 2000, page 1613)

**Q: What does the large tritium KIE tell you?**
**A:** The 1'-³H KIE of 1.163 indicates significant C1' rehybridization from sp³ (tetrahedral, 4 bonds) to sp² (planar, 3 bonds). When hydrogen's environment changes from 3D to 2D, its vibrational frequency changes detectably. This proves carbocation formation with geometry change. (Cite: Berti 2000, Figure 5)

**Q: If carbocations are unstable, why use this mechanism?**
**A:** The active site invests heavily in leaving group activation - the π-stacking network and Arg180 polarization make adenine such a good leaving group that it's energetically favorable despite the unstable intermediate. Ho 2009 showed ricin actually provides minimal carbocation stabilization; the mechanism is driven by making adenine want to leave. (Cite: Ho 2009 PNAS)

**Q: How long does the intermediate last?**
**A:** At least 10⁻¹² seconds (one picosecond) based on the KIE pattern. That's incredibly brief on human timescale but 1000x longer than a free carbocation in water would last. The enzyme-bound intermediate exists long enough to be considered a real chemical species, not just a transition state. (Cite: Berti 2000)

### About the Structure

**Q: What's the role of Arg180?**
**A:** Mutagenesis studies by Frankel 1990 showed it's essential - mutations destroy activity. The structure and KIE data suggest it polarizes the adenine base, contributing to leaving group activation. It may protonate adenine at N3, though the exact protonation state during catalysis isn't fully resolved. (Cite: Frankel 1990, Berti 2000)

**Q: What does Glu177 do?**
**A:** Glu177 has a dual role. First, it provides weak electrostatic stabilization to the C1' carbocation. Second, it acts as a general base to activate water, generating the hydroxide nucleophile. The small 2'-³H KIE rules out that Glu177 deprotonates the 2'-OH; instead it likely stabilizes electrostatically and activates bulk water. (Cite: Frankel 1990, Roday 2007)

**Q: Why are Tyr80 and Tyr123 important?**
**A:** They create a π-stacking sandwich around adenine. This aromatic network stabilizes the leaving group through electron delocalization, making the N9-C1' bond easier to break. Ho 2009 described it as "quadruple π-stacking" when including the adjacent guanine base, and identified leaving group activation as the primary catalytic driving force. (Cite: Jasheway 2011, Ho 2009)

### About Uncertainties (Honest Answers)

**Q: Is the adenine protonated?**
**A:** That's not fully resolved. Chen 1998 ruled out N7 protonation, and the mechanism likely involves N3 based on Arg180's position, but the exact protonation state at the moment of bond cleavage is still debated in the literature. The term "cationic polarization" is used, which could mean either proton transfer or electrostatic interaction.

**Q: When does water attack relative to bond breaking?**
**A:** The KIE data tells us bond cleavage is (partially) rate-limiting and happens before water attack - that's what DN*AN means. But the exact timing of water activation by Glu177 relative to adenine departure isn't precisely known. The carbocation exists briefly before attack, but whether water is already activated or becomes activated during the carbocation lifetime isn't clear.

**Q: How much does Glu177 stabilize the carbocation?**
**A:** Less than expected! Ho 2009 found "remarkable lack of ribocation stabilization" compared to other glycosidases. Roday 2007 proposed direct electrostatic interaction based on small 2'-³H KIE, but used the word "may" - it's still being refined. The current model is weak stabilization, not strong like other enzymes.

---

## PowerPoint Assembly Checklist

### Panel 1 - ChimeraX Image

- [ ] Color Arg180 purple in ChimeraX
- [ ] Position view showing active site clearly
- [ ] Save high-res image (3840x2160, supersample 3)
- [ ] Import to PowerPoint slide
- [ ] Add arrows pointing to:
  - [ ] Tyr80 & Tyr123 (π-stacking)
  - [ ] Arg180 purple (leaving group activation)
  - [ ] Glu177 (dual role)
  - [ ] N9-C1' bond on nucleotide (cleavage site)
  - [ ] Adenine (substrate/leaving group)
- [ ] Add title: "Ricin Active Site Architecture"

### Panel 2 - Berti Figure + KIE Data

- [ ] Download Berti et al. 2000 JACS paper from library
- [ ] Extract Figure 5 or 6 (transition state structure)
- [ ] Import to PowerPoint
- [ ] Add proper citation below figure:
  - "Figure adapted from Berti, P.J., et al. (2000) J. Am. Chem. Soc. 122:1609-1617"
- [ ] Add text box with key KIE values:
  - 1'-³H KIE = 1.163 (C1' rehybridization)
  - 1'-¹⁴C KIE = 1.015 (stepwise mechanism)
- [ ] Add title: "DN*AN Mechanism from Kinetic Isotope Effects"

### Overall Slide

- [ ] Ensure both panels visible on one slide
- [ ] Font size readable from back of room (≥24 pt for text, ≥32 pt for labels)
- [ ] Color scheme professional (avoid red/green for colorblind accessibility)
- [ ] Slide number and your name in footer
- [ ] Total file size reasonable for email/upload (<10 MB if possible)

---

## Practice & Timing

### Rehearsal Checklist

- [ ] Practice out loud with timer (NOT in your head)
- [ ] Record yourself (phone video) - watch for:
  - [ ] Pointing at right parts of slide
  - [ ] Eye contact (not reading)
  - [ ] Steady pace (not rushed)
  - [ ] Clear pronunciation of terms
- [ ] Practice 5+ times until you can do it in 55-58 seconds consistently
- [ ] Have buffer for transitions/breathing

### Common Timing Mistakes

- **Too fast:** Racing through because nervous - loses audience
- **Too slow:** Trying to say everything - gets cut off at 60s (graded!)
- **Wrong emphasis:** Spending time on setup instead of mechanism

### Optimal Pacing

- **Seconds 0-10:** Setup (what we're looking at)
- **Seconds 10-45:** Core science (KIE methodology + results)
- **Seconds 45-55:** Significance (why it matters)
- **Seconds 55-60:** Buffer/conclusion

---

## Files in Your Working Directory (C:\Users\jessi\try2\)

### Documentation Files Created

1. **ricin_active_site_residues.md**
   - All 14 active site residues with roles and literature citations
   - Quick reference for which residues do what

2. **ricin_mechanism_detailed_with_cites.md**
   - Step-by-step mechanism breakdown
   - Evidence for each step with specific citations
   - Uncertainties clearly marked
   - Defense preparation roadmap

3. **hidden_support_residues.md**
   - Which residues we simplified to ribbon-only
   - Commands to restore them if needed

4. **visualization_simplification_log.md**
   - Record of what we did to the ChimeraX view
   - Step-by-step simplification process

5. **project_status_and_deliverables.md**
   - Project overview with one-minute strategy
   - SMILES for ChemDoodle (not used - using Berti figure instead)
   - Carbocation context in biochemistry

6. **FINAL_PRESENTATION_GUIDE.md** ← THIS FILE
   - Complete guide for executing the presentation
   - Everything in one place

### Zotero Library Contents (11 papers total)

**Essential Reading (read before Thursday):**
1. ⭐ **Berti et al. (2000) JACS 122:1609** - THE MECHANISTIC PAPER (read this!)
2. **Ho et al. (2009) PNAS 106:20276** - Leaving group activation finding
3. **Frankel et al. (1990) MCB 10:6257** - Arg180/Glu177 mutagenesis

**Supporting Papers (skim if time):**
4. Berti et al. (2000) JACS 122:6527 - DNA comparison
5. Chen et al. (1998) Biochemistry 37:11605 - Kinetics
6. Roday et al. (2007) Biochemistry 46:6169 - Glu177 role
7. Roday et al. (2004) Biochemistry 43:4923 - Inhibitor design

**Structural Papers (reference as needed):**
8. Carra et al. (2007) BMC Struct Biol 7:72 - 2p8n structure
9. Kim et al. (2023) J Enzyme Inhib - Active site review
10. Kim (2022) BBRC - Conformational changes
11. Jasheway et al. (2011) Toxins 3:1233 - Inhibitor design review

### ChimeraX Session

**Current state:**
- Two models loaded: #1 (2p8n), #2 (430D)
- Visible residues: 78-213
- Sticks shown: Tyr80, Tyr123, Glu177, Arg180, Trp211, ligands
- Light blue ribbon base color
- Dark blue ribbon for Val81, Gly121, Asn122

**Still needs:**
- Arg180 colored purple: `color #1:180 purple`
- View positioning for optimal angle
- High-res image export

---

## When You Return Thursday

### Immediate Tasks

1. **Read Berti et al. (2000) JACS 122:1609**
   - Focus on Abstract, Introduction, Results (Figures 5/6), Discussion
   - Understand Table 1 (KIE values)
   - Don't stress about all the quantum chemistry details

2. **Check LitMaps for newer papers**
   - Search for papers citing Berti 2000
   - Look for any mechanism refinements 2000-2025
   - Ask me to add important ones to Zotero

3. **Finalize ChimeraX Panel 1**
   - Color Arg180 purple
   - Position view
   - Export high-res image

4. **Get Berti Figure from library**
   - Download paper PDF
   - Extract Figure 5 or 6 for Panel 2

5. **Assemble PowerPoint**
   - Import both panels
   - Add annotations/arrows
   - Practice with timer

### Questions to Ask Me When You're Back

After reading Berti 2000, you might want help with:
- "Can you explain what they mean by [specific term]?"
- "Figure 5 shows X - how do I interpret this?"
- "I found this 2015 paper in LitMaps - is it relevant?"
- "How do I phrase this uncertainty appropriately?"

I'm here to tutor you through the mechanistic details, not just dump information. We'll work through anything confusing together.

---

## Final Notes

**What makes this presentation strong:**

✅ **Primary literature focus** - You're reporting Berti's experimental work, not a textbook mechanism

✅ **Appropriate uncertainty** - You acknowledge what's known vs. what's speculative

✅ **Structure-mechanism connection** - Panel 1 (where) + Panel 2 (what/how) tells complete story

✅ **Graduate-level sophistication** - Understanding KIE methodology, not just accepting conclusions

✅ **Honest about complexity** - Not oversimplifying for undergrads

**What to avoid:**

❌ Claiming to understand everything perfectly

❌ Hand-waving over the KIE evidence

❌ Ignoring the Ho 2009 surprise about carbocation stabilization

❌ Going over 60 seconds (GRADED!)

---

**You've got this.** The intellectual work - reading Berti, interpreting the KIEs, connecting to structure - is exactly what they want to see. Everything else is just scaffolding to get you there efficiently.

Good luck with test prep and lab. Come back Thursday ready to read some organic chemistry and ask me to explain the confusing parts!

---

**Quick Reference: Where Is Everything?**

- **ChimeraX session:** Currently open (models #1 and #2 loaded)
- **Working directory:** C:\Users\jessi\try2\
- **Zotero library:** "Incoming" collection, 11 papers
- **Key paper:** Berti 2000 JACS (item key: CZJFJBMT)
- **This guide:** FINAL_PRESENTATION_GUIDE.md

**Commands you'll need Thursday:**

```bash
# In ChimeraX to finish Panel 1:
color #1:180 purple
save C:\Users\jessi\try2\panel1_ricin_active_site.png width 3840 height 2160 supersample 3
```

**That's it. See you Thursday!**
