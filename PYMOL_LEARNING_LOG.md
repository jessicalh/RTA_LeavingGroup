# PyMOL Learning & Experimentation Log

**Session Start:** 2025-11-16
**Goal:** Build substrate state matching ChimeraX quality, then learn to create mechanism states

---

## First Build - Substrate State (Alignment Test)

**Image saved:** `C:\Users\jessi\try2\test_alignment.png`

**What I built:**
- Loaded 2p8n (ricin structure)
- Loaded 430D (for full nucleotide with ribose)
- Aligned 430D nucleotide A:9 to 2p8n adenine position
- Showed ribbon for residues 78-213 (light blue)
- Showed sticks for key residues:
  - TYR 80, TYR 123 (by element)
  - ARG 180 (purple)
  - GLU 177, TRP 211 (by element)
- Showed nucleotide from 430D as sticks (by element)
- Centered and zoomed on nucleotide
- White background

**Check needed:**
- Did the alignment work? (Is 430D nucleotide overlapping where 2p8n adenine was?)
- Does it match our ChimeraX view quality?
- Are key residues visible and clear?

---

## PyMOL View Control - What I'm Learning

### **Grid Mode Behavior:**
- `set grid_mode, 1` - Turns on multi-panel mode
- Each object gets its own panel
- Views are INDEPENDENT - need to set camera for each
- Problem I had: Was showing whole protein in each panel, not zoomed on active site

### **Zoom vs Center:**
- `center selection` - Moves camera to center on selection
- `zoom selection, buffer` - Zooms to fit selection with buffer distance
- `orient selection` - Rotates to best view of selection
- **Key insight:** In grid mode, need to do this FOR EACH object/panel separately

### **Selection for Zoom:**
- `zoom nuc_430d, 10` - Shows nucleotide with 10 Å buffer
- Too much buffer = shows whole protein (my mistake earlier)
- Too little buffer = can't see context
- Sweet spot probably: 5-8 Å buffer

### **Camera Synchronization in Grid Mode:**
- By default, each grid panel has independent camera
- Can copy view using `set_view` command
- Need to research: how to make all panels use same viewing angle

---

## Next Experiments (What I'll Try)

### **Experiment 1: Optimize Single View**
- Try different zoom levels (3, 5, 8, 10, 15)
- Try different viewing angles
- Find the angle that shows:
  - Tyr sandwich clearly
  - Arg180 position to N3
  - N9-C1' bond visible
  - Glu177 in frame
- Save best views for comparison

### **Experiment 2: Grid Mode View Matching**
- Create state_A and state_B
- Figure out how to make them show same viewing angle
- Methods to try:
  - `get_view` from state_A, `set_view` for state_B
  - Align objects before grid mode
  - Copy camera parameters

### **Experiment 3: Carbocation State Building**
- Copy state_A to state_B
- Unbond N9-C1' in state_B
- Translate adenine portion (try different distances: 3, 5, 8 Å)
- Add +1 label to C1'
- Find optimal separation distance (visible gap but not too far)

### **Experiment 4: Rendering Quality**
- Test ray tracing vs simple PNG
- Compare file sizes and quality
- Find fastest render that still looks good
- Test different DPI settings (150, 300)

### **Experiment 5: Label Visibility**
- Try different label sizes
- Try different label colors (for +1 charge)
- Try different label positions (offset from atom)
- Make sure readable but not intrusive

---

## PyMOL Commands I'm Mastering

### **Object Management:**
```python
create new_object, selection  # Make new object from selection
delete object_name            # Remove object
copy new_obj, old_obj         # Duplicate object
```

### **Display Control:**
```python
hide everything               # Clear slate
show cartoon, selection       # Show secondary structure
show sticks, selection        # Show stick representation
color colorname, selection    # Color selection
util.cbag selection          # Color by atom (element) - gray carbons
```

### **View Manipulation:**
```python
center selection             # Move camera center
zoom selection, buffer       # Zoom to fit with buffer
orient selection            # Rotate for best view
get_view                    # Get current camera parameters
set_view [params]           # Set camera to specific view
```

### **Grid Mode:**
```python
set grid_mode, 1            # Enable grid panels
set grid_slot, N, object    # Assign object to slot N
```

### **Editing:**
```python
unbond atom1, atom2         # Break bond
translate [x,y,z], selection # Move selection in space
```

### **Labels:**
```python
label selection, "text"     # Add text label
label selection, expression # Label with property (e.g., formal_charge)
```

### **Export:**
```python
png filename, width=X, height=Y, dpi=Z  # Save image
ray width, height                       # Ray trace specific size
```

---

## Questions I Need to Answer

**About grid mode:**
- How do I ensure both panels show same viewing angle?
- Can I set one view and apply to all panels?
- Or do I need to manually set each?

**About the carbocation:**
- When I unbond and translate, does geometry automatically adjust (sp² for C1')?
- Or do I need to manually edit geometry?
- How do I make C1' look planar?

**About rendering:**
- What's the sweet spot for DPI (quality vs file size)?
- Does ray tracing significantly improve the look?
- How long does ray take for complex scenes?

**About the overall composition:**
- Two panels enough or need three (substrate, intermediate, product)?
- Should protein fragments be visible in ALL panels or minimal?
- How much active site context is optimal?

---

## What I'll Deliver Friday

**By Friday morning, I'll have:**
1. Multiple test images showing different zoom levels, angles, separations
2. Documentation of what works and what doesn't
3. Understanding of PyMOL view controls in grid mode
4. Recommendations for final composition based on experiments
5. Clean workflow for building each state properly

**You'll be able to:**
- Review multiple options
- Pick the approach you like best
- Give feedback for final refinement
- We'll iterate over the weekend to perfection

---

## Current Session Status

**PyMOL is still open with:**
- ricin (2p8n structure)
- rna (430D structure)
- nuc_430d selection (nucleotide A:9)
- Current view: single panel showing substrate state

**Files saved:**
- `test_alignment.png` - First attempt at matching ChimeraX view

**I'll continue experimenting and save multiple versions for you to review.**

---

**You focus on stats. I'll play with PyMOL and figure out the best way to create these mechanism states with proper view control. Check back when you have time.**
