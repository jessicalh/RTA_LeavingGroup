# The Depurination Mechanism Slide - Final Execution Plan

**Date:** 2025-11-16
**Deadline:** Monday
**Context:** Slide 8 of 7-slide ricin lifecycle presentation (30% of grade, weeder assignment)
**Time:** ONE MINUTE (exactly 60 seconds)
**Goal:** Show HOW RTA kills the ribosome - complete the narrative arc

---

## The Story Arc Context

**Your presentation flow:**
1. Proricin gene/protein structure
2. Toxin processing/maturation
3. Cell entry and trafficking
4. RTA translocation to cytosol
5. Electrostatics of ribosome binding (your successful slide)
6. → **Depurination mechanism** ← THIS SLIDE
7. Cell death cascade

**This slide is the CLIMAX:**
- From "RTA finds ribosome" → "ribosome dies"
- Molecular mechanism explains clinical timeline
- Completes the lifecycle story

---

## The Slide Design (Two Visuals)

### **Visual 1: Active Site Structure (Left, 60% of slide)**

**What it shows:**
- ChimeraX image we've built
- Tyr80-Adenine-Tyr123 sandwich
- Arg180 (PURPLE, prominent)
- Adenine-ribose nucleotide from 430D overlay
- Glu177 (for water activation reference)
- Clean, focused on catalytic machinery

**PowerPoint annotations TO ADD:**
- **RED bold arrows** (thick, 10-15 pt): From Tyr80 → Adenine, from Tyr123 → Adenine
  - Label: "π-donation"
- **BLUE bold arrows** (thick): From N9 region → Arg180
  - Label: "Polarization"
- **Highlight box or dashed circle:** Around N9-C1' bond
  - Label: "Breaks here"
- **Arrow from Glu177:** Toward C1' region
  - Label: "H₂O activation"

**Purpose:** Shows WHERE and HOW structure enables mechanism

---

### **Visual 2: Three-State Mechanism (Right, 40% of slide)**

**What you'll draw (simple, clean):**

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  SUBSTRATE  │  →  │ CARBOCATION │  →  │   PRODUCT   │
│             │  D  │             │ AN  │             │
│ Ade-N9-C1'  │     │ Ade  +C1'⁺  │     │ Ade  C1'-OH │
│             │     │             │     │             │
└─────────────┘     └─────────────┘     └─────────────┘

Leaving group         Intermediate        Water attack
activation           (~10⁻¹² s)          completes
Tyr-Arg synergy      Glu177 stabilizes   Glu177 → OH⁻
```

**Drawing instructions:**
- Three boxes/panels showing states
- Simple chemical structures (can be schematic, not perfect ChemDoodle)
- Bold D and AN labels
- Text under each state explaining what's happening
- Arrows between states

**Alternative:** Use/adapt Polito 2019 Figure 2c if you download it and it's clean
- Cite: "Mechanism adapted from Polito et al. 2019"
- Modify if needed to match your emphasis

**Purpose:** Shows WHAT happens chemically step-by-step

---

## The 60-Second Script (Narrative Mode)

### **Opening (0-20 seconds) - The Setup:**

"Once RTA reaches the ribosome, it recognizes this single adenine in the sarcin-ricin loop. [Point laser to ChimeraX structure] The active site architecture creates a leaving group activation system.

[Point to Tyr] Tyrosines sandwich the adenine, stabilizing its aromatic ring through electron donation [point to red arrows], while [point to Arg180 purple] polarized arginine pulls electrons from the N9-C1' bond [point to blue arrows, then bond], making it ready to break."

### **Middle (20-40 seconds) - The Kill:**

"[Point to mechanism scheme, first arrow] The bond dissociates - the D step of this DN-star-AN mechanism - forming a carbocation intermediate [point to middle panel] that persists for one picosecond.

[Point to Glu177 on structure, then back to mechanism] Glu177 stabilizes this intermediate weakly while activating water to generate hydroxide, which attacks the carbocation [point to final arrow], completing depurination."

### **Closing (40-60 seconds) - The Consequence:**

"[Gesture encompassing structure] This molecular event - breaking a single N-glycosidic bond - happens 220 times per minute. One RTA molecule inactivates over 1500 ribosomes per hour.

[Return to audience, away from slide] This is why ricin's LD50 is picomolar and why symptoms appear within hours of exposure. The molecular mechanism explains the clinical timeline we saw earlier."

**Total time: exactly 60 seconds**
**Flow: Structure → Chemistry → Toxicity**
**Narrative: Completes the lifecycle story**

---

## What Makes This Work (Merit/Distinction Quality)

✅ **Structure-function link:** Visual 1 shows structural basis for leaving group activation

✅ **Mechanism clarity:** DN*AN explained through visuals, not just stated

✅ **Evidence-based:** References Berti 2000 (KIE proof), Polito 2019 (mechanism)

✅ **Quantitative elements:** Lifetime (10⁻¹² s), turnover (220/min), consequences (1500/hr)

✅ **Narrative coherence:** Connects molecular event to organismal toxicity

✅ **Original synthesis:** Structure arrows + mechanism scheme is YOUR integration

✅ **Professional execution:** Clean graphics, proper citations, practiced delivery

✅ **Not glib:** Shows understanding of electronics (electron flow) and kinetics (DN*AN)

✅ **Not overcomplicated:** Focused story, not trying to teach everything

---

## Sunday Execution Checklist

### **Part 1: Finalize ChimeraX Structure (30 minutes)**

**Commands to execute:**
```bash
# Color Arg180 purple (presentation standard)
color #1:180 purple

# Optional: verify everything else is correct
info residues #1 @@display=true  # Should show your key residues

# Position the view optimally
# - Center on adenine
# - Show Tyr sandwich clearly
# - Arg180 visible and prominent
# - Glu177 in frame

# Save high-resolution image
# [Replace path with your preferred location]
save C:\Users\jessi\try2\slide8_mechanism_structure.png width 3840 height 2160 supersample 3 transparentBackground false
```

**Quality check:**
- [ ] Arg180 is purple and stands out
- [ ] Tyr80 and Tyr123 clearly flank adenine
- [ ] N9-C1' bond is visible
- [ ] Glu177 is in frame
- [ ] Image is crisp (check at full size)
- [ ] Background is white/neutral (not black)

---

### **Part 2: Get Polito Figure 2c (30 minutes)**

**Download paper:**
- **Open access:** https://www.mdpi.com/2072-6651/11/6/324
- Go to Figures section
- Find Figure 2c (mechanism schematic)
- Download high-res version

**Evaluate figure:**
- Is it clean enough to use directly?
- Does it show all three states clearly?
- Can you extract just panel (c) if it's multi-panel?

**Decision point:**
- ✅ **If clean:** Use it, cite "Adapted from Polito et al. 2019"
- ❌ **If too complex:** Draw your own simple version (1 hour in PowerPoint or by hand)

---

### **Part 3: Create Simple Mechanism Scheme (1 hour if drawing yourself)**

**If NOT using Polito figure directly:**

**Option A: PowerPoint shapes**
- Three rectangles for three states
- Text boxes with simple notation:
  - "Ade—C1'—Ribose"
  - "Ade + ⁺C1'—Ribose"
  - "Ade + HO—C1'—Ribose"
- Arrows between
- Labels underneath

**Option B: Hand-draw and scan**
- Literally draw three chemical states on paper
- Take photo/scan
- Clean up in PowerPoint
- Has "authentic work" feel your reviewers liked

**Option C: Trace from Polito**
- Open Polito Figure 2c in image editor
- Trace the key elements
- Redraw simplified
- Cite as "Based on Polito 2019"

**Include in mechanism visual:**
- Three states clearly separated
- **D** label (dissociation)
- ***** label (intermediate, with lifetime)
- **AN** label (water attack)
- Brief text under each explaining structural role

---

### **Part 4: PowerPoint Integration (1-2 hours)**

**Slide layout:**

```
┌─────────────────────────────────────────────────────┐
│  Title: Ricin Depurination - The Molecular Kill     │
├──────────────────┬──────────────────────────────────┤
│                  │                                  │
│   CHIMERAX       │    MECHANISM SCHEME              │
│   STRUCTURE      │                                  │
│   (Visual 1)     │    [Substrate] → [Int] → [Prod]  │
│                  │         D         *        AN     │
│   [with arrows   │                                  │
│    added in PPT] │    Text under each state         │
│                  │                                  │
├──────────────────┴──────────────────────────────────┤
│  Citations: Berti 2000 (KIE), Polito 2019 (review)  │
└─────────────────────────────────────────────────────┘
```

**Add to ChimeraX structure (using PowerPoint shapes/arrows):**

1. **Red arrows** (electron donation):
   - From Tyr80 → adenine (curved, thick, bright red)
   - From Tyr123 → adenine (curved, thick, bright red)
   - Label group: "π-donation stabilizes leaving group"

2. **Blue arrows** (electron withdrawal):
   - From N9-C1' bond region → toward Arg180 (straight, thick, bright blue)
   - Label: "Polarization weakens bond"

3. **Green arrow** (water attack):
   - From Glu177 → C1' region (curved, thick, bright green)
   - Label: "H₂O activation & attack"

4. **Highlight box:**
   - Dashed box or circle around N9-C1' bond
   - Label: "Cleavage site"

**Formatting:**
- Arrows: 10-15 pt width (visible from back of room)
- Labels: 20-24 pt font (readable)
- Colors: Saturated/bright (not pastels - need to pop)
- Consistent style (all arrows same type)

---

### **Part 5: Practice & Timing (30 minutes)**

**Practice elements:**

1. **Record yourself** (phone video)
   - Watch for: laser pointing accuracy, pacing, eye contact
   - Are you at 60 seconds or 75? (trim if over)

2. **Laser pointer choreography:**
   - When you say "Tyr sandwich" → laser circles Tyr80 and Tyr123
   - When you say "Arg180" → laser on purple Arg
   - When you say "bond breaks" → laser on N9-C1' region
   - When you say "carbocation" → laser on mechanism middle panel
   - When you say "220 times per minute" → laser off, face audience

3. **Transition smoothness:**
   - From structure (Visual 1) to mechanism (Visual 2) should be fluid
   - Practice pointing between them
   - "This [point structure] leads to this [point mechanism]"

4. **Story arc practice:**
   - Last line MUST connect to next slide or bring closure to presentation
   - "This molecular mechanism explains the clinical timeline" → next slide about cell death?
   - OR: "And this is how one molecule becomes picomolar toxicity" → conclusion

**Timing checkpoints:**
- 20 sec mark: Should be finishing "leaving group activation"
- 40 sec mark: Should be at "water attack completes"
- 55 sec mark: Should be starting consequence/lifecycle connection
- 60 sec: Done, clean finish

---

## Key Papers in Your Zotero (For Defense)

**Primary evidence:**
1. **Berti et al. (2000) JACS 122:1609** - KIE proof of DN*AN mechanism
   - Item key: CZJFJBMT
   - Use for: "How do we know it's stepwise?"

2. **Ho et al. (2009) PNAS 106:20276** - Leaving group activation
   - Item key: VJ5WGUQM
   - Use for: "Why is leaving group activation important?"

3. **Polito et al. (2019) Toxins 11:324** - Mechanism review with Figure 2c
   - Item key: 4VTA372D
   - Use for: "Where did you get the mechanism scheme?"

**Supporting:**
4. **Frankel et al. (1990) MCB 10:6257** - Arg180/Glu177 mutagenesis
5. **Chen et al. (1998) Biochemistry 37:11605** - Kinetics, kcat value
6. **Carra et al. (2007) BMC Struct Biol 7:72** - Your structure (2p8n)

---

## Documentation Files Created

**In C:\Users\jessi\try2\:**

1. **FINAL_SLIDE_PLAN.md** ← THIS FILE
   - Complete execution plan for Sunday
   - 60-second script
   - Checklist and timing

2. **ricin_mechanism_detailed_with_cites.md**
   - Deep dive on each mechanistic step
   - Evidence for each claim
   - Defense preparation
   - Use for: Understanding before building slide

3. **ricin_active_site_residues.md**
   - All 14 residues with roles
   - Quick reference for which residues do what

4. **gibbs_energy_estimation_methodology.md**
   - Full thermodynamic analysis (MATLAB code included)
   - Use if: You want energy diagram OR get questioned on energetics
   - Not needed for main slide (story mode, not math mode)

5. **FINAL_PRESENTATION_GUIDE.md**
   - Earlier comprehensive guide
   - Defense Q&A prep
   - Carbocation chemistry explained

6. **visualization_simplification_log.md**
   - Record of ChimeraX simplifications
   - What we hid/showed and why

---

## The Narrative Script (Your 60 Seconds)

### **Section 1: Setup (0-20 seconds)**

"Once RTA reaches the ribosome, it recognizes this single adenine in the sarcin-ricin loop.

[LASER: Circle the structure]

The active site architecture creates a leaving group activation system.

[LASER: Circle Tyr80 and Tyr123]

Tyrosines sandwich the adenine, stabilizing its aromatic ring through electron donation

[LASER: Trace red arrows]

while polarized arginine

[LASER: Point to purple Arg180]

pulls electrons from the N9-C1' bond

[LASER: Point to blue arrows, then to bond highlight]

making it ready to break."

**Checkpoint: 20 seconds**

---

### **Section 2: The Kill (20-40 seconds)**

"[LASER: Move to mechanism scheme, point to first arrow]

The bond dissociates - the D step of this DN-star-AN mechanism -

[LASER: Point to middle panel of mechanism]

forming a carbocation intermediate that persists for one picosecond.

[LASER: Point to Glu177 on structure]

Glu177 stabilizes this intermediate weakly

[LASER: Back to mechanism, point to final arrow]

while activating water to generate hydroxide, which attacks the carbocation, completing depurination."

**Checkpoint: 40 seconds**

---

### **Section 3: The Consequence (40-60 seconds)**

"[LASER: Encompass the whole structure, circular motion]

This molecular event - breaking a single N-glycosidic bond - happens 220 times per minute.

[LASER OFF, turn toward audience slightly]

One RTA molecule inactivates over 1500 ribosomes per hour.

[Face audience, no laser]

This is why ricin's LD50 is picomolar and why symptoms appear within hours of exposure. The molecular mechanism explains the clinical timeline."

**Checkpoint: 60 seconds - DONE**

---

## Execution Timeline (Sunday)

### **Morning Session (9 AM - 11:30 AM)**

**9:00-9:30 AM: ChimeraX finalization**
- Launch ChimeraX (session should still be open)
- Execute color command: `color #1:180 purple`
- Position view for optimal angle
- Test different views (rotate, zoom)
- Save final image (3840x2160, supersample 3)
- Verify image quality at full resolution

**9:30-10:30 AM: Download and evaluate Polito figure**
- Access paper: https://www.mdpi.com/2072-6651/11/6/324
- Navigate to Figure 2
- Download high-res version of panel (c)
- Evaluate: Can you use it directly or need to modify?
- If modifying: plan what changes needed

**10:30-11:30 AM: Create mechanism visual**
- If using Polito: crop, clean up, add emphasis
- If drawing: create three-state scheme
- Keep it SIMPLE and CLEAN
- Export as high-res PNG

---

### **Afternoon Session (2 PM - 4 PM)**

**2:00-3:30 PM: PowerPoint integration**

**Create slide:**
- Import ChimeraX structure (left side, 60%)
- Import mechanism scheme (right side, 40%)
- Title: "Ricin Depurination: The Molecular Kill" or similar

**Add annotations to structure:**
- RED arrows: Tyr80 → adenine, Tyr123 → adenine
  - Insert > Shapes > Block arrows or curves
  - Color: RGB(255, 0, 0) bright red
  - Width: 10-15 pt
  - Add text box: "π-donation"

- BLUE arrows: N9 region → Arg180
  - Color: RGB(0, 100, 255) bright blue
  - Width: 10-15 pt
  - Add text box: "Polarization"

- GREEN arrow: Glu177 → C1' region
  - Color: RGB(0, 200, 0) bright green
  - Width: 10-15 pt
  - Add text box: "H₂O activation"

- HIGHLIGHT: Dashed box around N9-C1' bond
  - Insert > Shapes > Rectangle
  - No fill, dashed border (3-4 pt)
  - Color: Orange or yellow
  - Label: "Cleavage site"

**Add citations:**
- Bottom of slide: "Mechanism: Berti et al. 2000 (KIE evidence), Polito et al. 2019 (review)"
- Font: 14-16 pt, subtle but readable

**Quality check:**
- View in presentation mode (full screen)
- Can you read everything from 10 feet away?
- Are arrows obvious?
- Does it look professional?

**3:30-4:00 PM: Practice with slide**
- Stand up, use laser pointer (or simulate)
- Practice script 3-5 times
- Time yourself each time
- Adjust if consistently over/under 60 seconds

---

### **Evening Session (7 PM - 8 PM) - Final Polish**

**7:00-7:30 PM: Refinements**
- Any adjustments from practice
- Check arrow placement
- Verify citations formatted correctly
- Spell check everything

**7:30-8:00 PM: Final practice**
- Record yourself on phone
- Watch playback:
  - Timing (hit 60 seconds ± 3)
  - Laser pointing (accurate, smooth)
  - Story flow (logical, engaging)
  - Confidence (not reading, conversational)

**8:00 PM: DONE**
- Save PowerPoint
- Backup file (email yourself, cloud storage)
- Relax - you're ready

---

## Defense Preparation (If Questioned)

### **Likely Questions:**

**Q: How do you know it's DN*AN and not concerted?**
**A:** "The small carbon-14 KIE at C1' - 0.993 - proves it's stepwise. Berti showed that if bond breaking and water attack were simultaneous, this value would be much larger, around 1.03-1.04. The small value means the C1' bonding is already in the carbocation state at the transition state for water attack, proving there's a discrete intermediate."

**Q: How long does the intermediate last?**
**A:** "Berti's KIE pattern indicates at least 10⁻¹² seconds - one picosecond. That's incredibly brief but 1000 times longer than a free carbocation in water, showing the active site provides some stabilization even though Ho 2009 found it was weaker than expected."

**Q: What's the activation barrier?**
**A:** "Using the Eyring equation with the measured turnover rate of 3.65 per second, the overall activation barrier is approximately 16.5 kcal/mol. This is consistent with the chemistry happening very rapidly while substrate binding and product release limit the overall rate."

**Q: Why is leaving group activation important?**
**A:** "Ho and colleagues in 2009 found that ricin achieves catalysis primarily through making adenine want to leave, rather than stabilizing the carbocation strongly. This was surprising and changes how we think about designing inhibitors - you need to block the leaving group activation, not just mimic the carbocation."

**Q: What does Glu177 do?**
**A:** "It has a dual role. First, it provides electrostatic stabilization to the carbocation intermediate. Second, it acts as a general base to activate water, generating hydroxide for the nucleophilic attack. Frankel's 1990 mutagenesis showed it's essential - mutations at 177 destroy activity."

**Q: How does this relate to toxicity?**
**A:** "The rapid turnover - 220 per minute - means one RTA molecule can inactivate 1500 ribosomes per hour. Since depurination is irreversible, each event permanently kills a ribosome. This amplification explains the picomolar LD50 and the rapid onset of symptoms we see clinically."

---

## Backup Plans (If Things Go Wrong)

### **If ChimeraX crashes/won't save:**
- Take screenshot (Windows: Win+Shift+S)
- Lower quality but acceptable
- Crop and use

### **If Polito figure is unusable:**
- Draw simple three-box scheme in PowerPoint (30 minutes)
- Keep it minimal - boxes with text notation
- Still works, just less polished

### **If you run out of time Sunday:**
**Minimum viable slide:**
- ChimeraX structure only
- Text overlays with three steps
- Arrows added in PowerPoint
- No separate mechanism visual
- Still tells the story, just simpler

### **If timing is off in practice:**
**Too long (>65 seconds):**
- Cut the quantitative details (1500/hr, picomolar)
- Just say "rapid turnover explains toxicity"
- Focus on mechanism, less on consequences

**Too short (<55 seconds):**
- Add one structural detail: "The tyrosines are positioned exactly 3.5 angstroms from adenine"
- Elaborate slightly on carbocation: "This unstable intermediate is the key to the stepwise mechanism"

---

## What This Slide Demonstrates (Grading Perspective)

**For a weeder assignment, this shows:**

✅ **Literature synthesis** - Combined Berti (evidence), Polito (mechanism), structural data (PDB)

✅ **Structure-function understanding** - Arrows explicitly connect structure to electronic effects

✅ **Mechanistic thinking** - DN*AN explained with chemical understanding, not just memorized

✅ **Quantitative literacy** - Lifetime, turnover rate, consequence all numerical

✅ **Communication skills** - Complex chemistry made clear in 60 seconds

✅ **Scientific maturity** - Proper citations, evidence-based claims, not overstated

✅ **Narrative coherence** - Completes your presentation's lifecycle story

✅ **Professional execution** - Clean visuals, practiced delivery

**This is merit/distinction level work** - it's thoughtful, well-executed, and demonstrates real understanding.

---

## Final Notes

### **What NOT to do:**

❌ Try to squeeze in energy diagram + mechanism + structure (too much)
❌ Explain all the KIE values (save for Q&A)
❌ Apologize for simplifications (present confidently)
❌ Go over 60 seconds (graded, hard stop)
❌ Add animations (distracting, risky with projector)

### **What TO do:**

✅ Keep visuals clean and bold
✅ Connect molecular event to organismal outcome
✅ Use laser pointer deliberately (choreograph pointing)
✅ Cite your sources (shown on slide)
✅ Practice until 60 seconds is automatic
✅ Backup your file (email, cloud, USB)

### **Success criteria:**

**After your presentation, viewer should understand:**
1. HOW ricin kills the ribosome (mechanism steps)
2. WHY the structure enables this (leaving group activation)
3. WHY it's so toxic (fast, irreversible, amplified)

**They should think:**
"She really understands this. She connected the chemistry to the structure to the toxicity. That was clear and complete."

---

## The Honest Truth

**This is achievable:**
- 2.5-3 hours focused work Sunday
- Low technical risk (no complex calculations required)
- Story-driven, not methods-driven
- Plays to your strengths (clear thinking, narrative coherence)

**This is appropriate:**
- Matches the level of your other slides
- Completes the presentation arc
- Shows understanding without showing off
- Citable and defensible

**This can get merit/distinction:**
- Original synthesis (your integration, not copied)
- Clear structure-function link (the core requirement)
- Professional execution (clean, practiced)
- Story coherence (completes lifecycle narrative)

---

**You've got this. The exploration was worth it - you understand the chemistry deeply now, and that confidence will show when you present.**

**See you after Thursday deadlines. Crush stats, then come back and build this slide Sunday.**

---

## Quick Reference (Sunday Morning)

**When you sit down Sunday:**

1. Open this file (FINAL_SLIDE_PLAN.md)
2. Open ChimeraX (session should be saved)
3. Follow Part 1 checklist (30 min)
4. Download Polito paper, extract Figure 2c (30 min)
5. Open PowerPoint, start building (2 hours)
6. Practice with timer (30 min)
7. Done by early afternoon

**Total time: ~4 hours with buffer**

**You'll be ready Monday.**

---

**End of execution plan.**
