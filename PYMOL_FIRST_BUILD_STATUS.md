# PyMOL Two-State Build - First Iteration Complete

**Created:** 2025-11-16
**Image saved:** C:\Users\jessi\try2\pymol_preview_2states.png

---

## What I Built

### **Left Panel: STATE A (Substrate)**

**Contains:**
- RTA active site (residues 78-213) as light blue cartoon
- Key residues as sticks:
  - TYR 80 (by element)
  - TYR 123 (by element)
  - ARG 180 (PURPLE)
  - GLU 177 (by element)
  - TRP 211 (by element)
- Full adenosine nucleotide from 430D (aligned to 2p8n position)
  - Adenine base connected to ribose via N9-C1' bond
  - All shown as sticks, colored by element

**Shows:** The substrate state - intact nucleotide in active site context

---

### **Right Panel: STATE B (Carbocation Intermediate)**

**Contains:**
- Same RTA active site residues (Tyr80, Tyr123, Arg180, Glu177, Trp211)
- Nucleotide with N9-C1' bond BROKEN
- Adenine base moved 3 Å away (showing separation)
- C1' labeled with "+1" (carbocation charge visible)

**Shows:** The intermediate state - adenine separated, carbocation formed, still in active site

---

## What to Look For

**Open the image:** `C:\Users\jessi\try2\pymol_preview_2states.png`

**Check:**
1. **Two panels side-by-side?** (grid mode should create this)
2. **Active site visible?** (Tyr sandwich, Arg purple, light blue ribbon)
3. **Nucleotide clear in left panel?** (intact, N9-C1' connected)
4. **Separation visible in right panel?** (gap between adenine and ribose)
5. **+1 label on C1'?** (in right panel, showing carbocation)
6. **Overall clarity?** (not too cluttered, story is clear)

---

## What Works About This Approach

✅ **Structure-function explicit** - Residues are RIGHT THERE showing their roles
✅ **Context maintained** - Active site doesn't disappear between states
✅ **Spatial story** - Shows WHERE in the protein each state exists
✅ **Simpler narration** - Point to Tyr, Arg, Glu in BOTH panels
✅ **Clean execution** - Used your ChimeraX decisions (which residues, which range)

---

## Feedback Needed

**Tell me what you'd like adjusted:**

**Positioning:**
- Adenine too far/not far enough in State B?
- Should I move it differently (up/down instead of sideways)?
- View angle good or rotate?

**Visibility:**
- Key residues clear enough?
- Nucleotide visible or lost in clutter?
- Labels readable?

**Content:**
- Need more residues shown?
- Need fewer (too cluttered)?
- Should ribbon be visible or hidden?

**Technical:**
- Do we need State C (product) or is 2 states enough?
- Should I adjust colors (Arg180 purple working?)
- Label size/position okay?

---

## Next Iterations (Based on Your Feedback)

**If you say:**
- "Looks good, make final version" → I'll ray trace high-res (30 min)
- "Adjust X" → I'll tweak and send new preview (15 min)
- "Add State C" → I'll build product state (30 min)
- "Change view angle" → I'll rotate and save new view (10 min)
- "Too cluttered" → I'll simplify (hide some residues, etc.)

**No rush.** Look at it over the next few days, think about it, tell me what changes would make it perfect for your story.

---

## Current PyMOL Session

**Objects in PyMOL:**
- state_A (substrate with active site)
- state_B (carbocation with active site)
- ricin (hidden, original protein)
- rna_430d (hidden, original RNA)

**Session is still open** - I can make changes anytime.

**To save session:** I can save it as a PyMOL session file (.pse) for you to open later if you want to explore/modify yourself.

---

**Take your time. When you've looked at it and have thoughts, let me know what adjustments you want. We'll iterate until it's exactly right.**

**Good luck with stats Thursday!**
