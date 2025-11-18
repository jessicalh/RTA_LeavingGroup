# PyMOL 3D Mechanism Visualization - Complete Guide
## Creating Three-State Depurination Mechanism in Publication-Quality 3D

**Date:** 2025-11-16
**For:** Slide 8 mechanism visualization (Visual 2)
**Tool:** PyMOL with MCP server integration
**Goal:** Three side-by-side 3D panels showing Substrate → Carbocation → Product

---

## Why PyMOL is Perfect for This

**Capabilities you need:**
✅ **Grid mode** - Automatic side-by-side panel layout (set grid_mode, 1)
✅ **Unbond** - Can break N9-C1' bond to show separation
✅ **Fragment positioning** - Move adenine away from ribose independently
✅ **Builder** - Add/remove atoms, modify geometry
✅ **Valence control** - Show bond orders, formal charges
✅ **Ray tracing** - Publication-quality rendering (shadows, transparency)
✅ **Label atoms** - Can show formal_charge, partial_charge on atoms
✅ **Sculpting** - Maintains proper geometry (sp² planarity for carbocation)

**Advantages over ChimeraX:**
- More flexible molecular editing
- Better grid mode for multi-panel layouts
- Direct control over bond creation/deletion
- Builder has geometry templates (sp³, sp², etc.)

**Advantages over ChemDoodle:**
- 3D (not just 2D)
- Real molecular coordinates from 430D structure
- Professional rendering
- You control everything

---

## The Three-State Visualization Strategy

### **Panel 1: Substrate (Michaelis Complex)**

**What to show:**
- Adenine-ribose from 430D (intact N9-C1' bond)
- Arg sidechain fragment (guanidinium group) near N3
- Two Tyr sidechains (phenol groups) above/below adenine
- Glu sidechain fragment near ribose
- Everything positioned as in active site

**Key features:**
- N9-C1' bond intact (single bond, visible)
- Adenine sandwiched between Tyr rings (~3.5 Å)
- Arg positioned ~3 Å from N3

**Labels to add:**
- "Substrate"
- Optional: Distance measurements

---

### **Panel 2: Carbocation Intermediate**

**What to show:**
- Adenine separated from ribose (5-6 Å gap)
- C1' with **+ charge label** visible
- C1' geometry PLANAR (sp², trigonal, 120° angles)
- Same Tyr, Arg, Glu fragments positioned
- Maybe water molecule near Glu

**Key features:**
- VISIBLE GAP between adenine and ribose
- C1' bonds arranged in plane (not tetrahedral)
- + symbol or "+1" near C1' carbon
- Adenine still between Tyr rings (hasn't left completely)

**Labels to add:**
- "Intermediate"
- "C1'⁺" or "+1" near the carbon
- "τ ~ 10⁻¹² s" (lifetime)

---

### **Panel 3: Product**

**What to show:**
- Adenine further away (10-12 Å)
- C1' bonded to OH group
- C1' geometry back to tetrahedral (sp³)
- Tyr, Arg, Glu fragments still visible

**Key features:**
- Adenine clearly separated (product released)
- OH group bonded to C1' (where adenine was)
- Geometry returned to tetrahedral

**Labels to add:**
- "Product"
- Optional: "Depurinated"

---

## PyMOL Workflow (Step-by-Step)

### **Setup Phase: Extract Starting Materials**

**Step 1: Load the nucleotide from 430D**
```python
# Using PyMOL MCP tools
mcp__chemviz__pymol_load_structure("430D", "nucleotide", "pdb")

# Select just the adenosine residue A:9
mcp__chemviz__pymol_execute_command("select nuc, chain A and resi 9")

# Create object from selection
mcp__chemviz__pymol_execute_command("create adenosine_substrate, nuc")

# Remove everything else
mcp__chemviz__pymol_execute_command("delete 430D")
```

**Step 2: Extract active site residues from 2p8n** (optional - for context)
```python
# Load ricin structure
mcp__chemviz__pymol_load_structure("2p8n", "ricin", "pdb")

# Extract key residues as fragments
mcp__chemviz__pymol_execute_command("select arg180, resi 180")
mcp__chemviz__pymol_execute_command("create arg_fragment, arg180")

mcp__chemviz__pymol_execute_command("select tyr80, resi 80")
mcp__chemviz__pymol_execute_command("create tyr80_fragment, tyr80")

mcp__chemviz__pymol_execute_command("select tyr123, resi 123")
mcp__chemviz__pymol_execute_command("create tyr123_fragment, tyr123")

mcp__chemviz__pymol_execute_command("select glu177, resi 177")
mcp__chemviz__pymol_execute_command("create glu_fragment, glu177")

# Delete the main protein
mcp__chemviz__pymol_execute_command("delete ricin")
```

---

### **State A: Build Substrate State**

**Step 3: Position fragments around substrate**
```python
# You'll have:
# - adenosine_substrate (the intact nucleotide)
# - arg_fragment, tyr80_fragment, tyr123_fragment, glu_fragment

# Set up viewing
mcp__chemviz__pymol_execute_command("hide everything")
mcp__chemviz__pymol_execute_command("show sticks, adenosine_substrate")
mcp__chemviz__pymol_execute_command("show sticks, arg_fragment")
mcp__chemviz__pymol_execute_command("show sticks, tyr80_fragment")
mcp__chemviz__pymol_execute_command("show sticks, tyr123_fragment")
mcp__chemviz__pymol_execute_command("show sticks, glu_fragment")

# Color by element
mcp__chemviz__pymol_color("byelement", "all")

# Create State A object
mcp__chemviz__pymol_execute_command("create state_A, adenosine_substrate or arg_fragment or tyr80_fragment or tyr123_fragment or glu_fragment")
```

---

### **State B: Build Carbocation Intermediate**

**Step 4: Break the N9-C1' bond**
```python
# Copy substrate to work on
mcp__chemviz__pymol_execute_command("create intermediate, adenosine_substrate")

# Select the N9 and C1' atoms
mcp__chemviz__pymol_execute_command("select n9_atom, intermediate and name N9")
mcp__chemviz__pymol_execute_command("select c1p_atom, intermediate and name C1'")

# CRITICAL: Break the bond
mcp__chemviz__pymol_execute_command("unbond n9_atom, c1p_atom")

# Now you have two fragments in same object
# Split them into separate objects to move independently
mcp__chemviz__pymol_execute_command("select adenine_part, intermediate and (name N9 or byres name N9)")
mcp__chemviz__pymol_execute_command("select ribose_part, intermediate and (name C1' or byres name C1')")

# Note: This is approximate - may need to refine selection
```

**Step 5: Position adenine away from ribose**
```python
# Method 1: Use translate command
mcp__chemviz__pymol_execute_command("translate [0, 5, 0], adenine_part")

# Or use GUI: Shift+Middle-click to drag in 3-Button Editing mode
# You'll do this manually in PyMOL GUI for precise positioning
```

**Step 6: Make C1' planar (sp²)**
```python
# This is tricky - PyMOL's sculpting resists this
# Options:
# A) Let PyMOL sculpting handle it (might auto-adjust)
# B) Manually adjust using Builder to change geometry to trigonal planar
# C) Accept slight tetrahedral character (viewer won't notice at this scale)

# Turn on sculpting to see
mcp__chemviz__pymol_execute_command("sculpt_activate intermediate")
```

**Step 7: Add charge label**
```python
# Label C1' with positive charge
mcp__chemviz__pymol_execute_command("label c1p_atom, '+1'")

# Or set formal charge (if PyMOL respects it)
mcp__chemviz__pymol_execute_command("alter c1p_atom, formal_charge=1")
mcp__chemviz__pymol_execute_command("label c1p_atom, formal_charge")
```

**Step 8: Position protein fragments**
```python
# Copy the protein fragments to this state
mcp__chemviz__pymol_execute_command("create state_B, intermediate or arg_fragment or tyr80_fragment or tyr123_fragment or glu_fragment")

# Optionally add water molecule near Glu
mcp__chemviz__pymol_execute_command("load water.pdb")  # Or build single H2O
# Position near Glu177 fragment
```

---

### **State C: Build Product**

**Step 9: Add OH to C1'**
```python
# Copy intermediate
mcp__chemviz__pymol_execute_command("create product, intermediate")

# Add OH group to C1'
# Method: Use Builder
# Pick C1' atom (Ctrl+Middle-click)
# Use: attach element=O, geometry=3, valence=2
# Then attach H to the O

# Or manually via commands:
mcp__chemviz__pymol_execute_command("select c1p, product and name C1'")
# Build OH... (this part is GUI-dependent in Builder)
```

**Step 10: Move adenine further away**
```python
# Select adenine in product state
mcp__chemviz__pymol_execute_command("select ade_product, product and resn ADE")

# Translate further away (showing it's leaving)
mcp__chemviz__pymol_execute_command("translate [0, 10, 0], ade_product")
```

**Step 11: Assemble final state**
```python
# Create State C with protein fragments
mcp__chemviz__pymol_execute_command("create state_C, product or arg_fragment or tyr80_fragment or tyr123_fragment or glu_fragment")
```

---

### **Grid Mode: Assemble Three-Panel View**

**Step 12: Enable grid mode for side-by-side display**
```python
# Make sure you have three objects: state_A, state_B, state_C
# Enable grid mode
mcp__chemviz__pymol_execute_command("set grid_mode, 1")

# PyMOL will automatically arrange them side-by-side

# Adjust grid layout (if needed)
mcp__chemviz__pymol_execute_command("set grid_slot, 1, state_A")  # Left panel
mcp__chemviz__pymol_execute_command("set grid_slot, 2, state_B")  # Middle panel
mcp__chemviz__pymol_execute_command("set grid_slot, 3, state_C")  # Right panel
```

**Step 13: Align views**
```python
# All three panels should show same orientation
# Align them if needed
mcp__chemviz__pymol_execute_command("align state_B, state_A")
mcp__chemviz__pymol_execute_command("align state_C, state_A")

# Set camera view (same for all)
mcp__chemviz__pymol_execute_command("orient")
mcp__chemviz__pymol_execute_command("zoom center, 10")  # Adjust zoom to show all fragments
```

---

### **Rendering: Publication Quality**

**Step 14: Set up rendering**
```python
# Set background white (for PowerPoint)
mcp__chemviz__pymol_execute_command("bg_color white")

# Set representation quality
mcp__chemviz__pymol_execute_command("set stick_radius, 0.25")
mcp__chemviz__pymol_execute_command("set sphere_scale, 0.3")

# Set ray tracing quality
mcp__chemviz__pymol_execute_command("set ray_trace_mode, 1")  # Best quality
mcp__chemviz__pymol_execute_command("set ray_shadows, 1")  # Shadows
mcp__chemviz__pymol_execute_command("set antialias, 2")  # Smooth edges

# Set output size
mcp__chemviz__pymol_execute_command("set ray_opaque_background, 1")  # Solid white
```

**Step 15: Ray trace and save**
```python
# This will take a few minutes to render
mcp__chemviz__pymol_save_image("mechanism_3states.png", width=3840, height=1280, dpi=300, ray=True)

# Alternative: Use MCP save_image with high DPI
# width=3840 gives you wide format for three panels
# height=1280 gives good aspect ratio (3:1)
```

---

## Alternative Simplified Approach (If Full Build is Too Complex)

### **Method: Use Existing Molecules + Manual Positioning**

Instead of building everything from scratch, use existing ligands and just position them:

**Step 1: Load adenine and ribose separately**
```python
# From PDB ligand database or build
# Adenine: ligand code ADE
# Ribose-phosphate: build or extract from nucleotide

mcp__chemviz__pymol_load_structure("adenine.pdb", "adenine", "local")
mcp__chemviz__pymol_load_structure("ribose.pdb", "ribose", "local")
```

**Step 2: Create three scenes with different positioning**
```python
# Scene 1 (Substrate): Position close, connected
mcp__chemviz__pymol_execute_command("translate [0, 0, 0], adenine")
mcp__chemviz__pymol_execute_command("translate [3, 0, 0], ribose")
# Manually adjust to look connected
mcp__chemviz__pymol_execute_command("create state_A, adenine or ribose")

# Scene 2 (Intermediate): Separate them
mcp__chemviz__pymol_execute_command("translate [0, 0, 0], adenine")
mcp__chemviz__pymol_execute_command("translate [6, 0, 0], ribose")
mcp__chemviz__pymol_execute_command("create state_B, adenine or ribose")
# Add +1 label to C1'

# Scene 3 (Product): Further separation + OH
# Add OH to ribose, move adenine away
mcp__chemviz__pymol_execute_command("create state_C, ...")
```

---

## Even Simpler: Focus on the Nucleotide Only

**Minimalist three-panel approach:**

**Just show the adenine-ribose nucleotide in three states:**
- No protein fragments (they're in Visual 1 already)
- Just the substrate transformation
- Cleaner, faster to build

**Panel 1:** Intact nucleotide (from 430D A:9)
**Panel 2:** Broken apart (adenine + ribose-P with gap, C1'⁺)
**Panel 3:** Ribose-OH + adenine away

**Advantage:**
- Less to build/position
- Focus is on the chemical transformation
- 2 hours work instead of 6
- Still 3D, still original

**You add context in Visual 1** (the structure with protein residues)

---

## Practical Friday/Saturday Workflow

### **Friday Afternoon (After Stats Test)**

**Session 1: Learning/Testing (2 hours)**
- Open PyMOL
- Test grid_mode with simple example
- Test unbond command on a practice molecule
- Test Builder for adding atoms
- **Goal: Understand the tools before building**

**Commands to practice:**
```python
# Test grid mode
fetch 1ubq
create test1, 1ubq
create test2, 1ubq
create test3, 1ubq
set grid_mode, 1
# Should see three panels

# Test unbond
fetch ATP  # or any small molecule
select atom1, name C1'
select atom2, name N9
unbond atom1, atom2
# Should see bond disappear
```

**Session 2: Build State A (2 hours)**
- Load 430D nucleotide A:9
- Extract it as clean object
- Position camera view
- Add protein fragments if using them
- Get ONE state perfect before continuing
- Save session

**Evening: Break**
- Let it sit overnight
- Fresh eyes Saturday

---

### **Saturday: Full Build Day**

**Morning (9 AM - 12 PM): Build States B & C**

**9:00-10:30: State B (Carbocation)**
- Copy State A
- Unbond N9-C1'
- Select adenine fragment, translate away (5-6 Å)
- Add +1 label to C1'
- Adjust C1' geometry to planar (if possible/worth it)
- Add water molecule near Glu (if using protein fragments)

**10:30-12:00: State C (Product)**
- Copy State B
- Use Builder to add OH to C1'
  - Pick C1' atom
  - Attach O (geometry=3, valence=2)
  - Attach H to O
- Move adenine further (10 Å)
- Verify geometry looks tetrahedral at C1'

**Afternoon (1 PM - 4 PM): Grid Layout & Rendering**

**1:00-2:00: Grid mode setup**
- Delete all objects except state_A, state_B, state_C
- Enable grid_mode
- Assign grid slots (1, 2, 3)
- Align views so all panels show same orientation
- Adjust camera to show all fragments in frame

**2:00-3:00: Styling**
- Set colors (by element or custom)
- Adjust stick radius for visibility
- Add labels to each panel
- Test different ray_trace_modes (0, 1, 2, 3)
- Choose best look

**3:00-4:00: Ray trace render**
- Set background white
- Set ray_opaque_background, 1
- Set dimensions (3840 x 1280 for three wide panels)
- Ray trace (this takes 5-10 minutes)
- Save high-res PNG
- Verify quality at full resolution

**Evening (7 PM - 9 PM): PowerPoint Integration**
- Import 3D mechanism image
- Import ChimeraX structure (Visual 1)
- Layout both on slide
- Add annotations (D, *, AN labels)
- Add brief text under each state
- Add citations

---

## PyMOL MCP Commands Reference

**Based on your MCP server tools:**

### Loading and Creating
```python
# Load from PDB
mcp__chemviz__pymol_load_structure(source, name, format)

# Execute any PyMOL command
mcp__chemviz__pymol_execute_command(command)

# Examples:
mcp__chemviz__pymol_execute_command("create new_obj, selection")
mcp__chemviz__pymol_execute_command("unbond atom1, atom2")
mcp__chemviz__pymol_execute_command("translate [x, y, z], object")
```

### Styling
```python
# Set representation
mcp__chemviz__pymol_set_representation(selection, representation, show)

# Color
mcp__chemviz__pymol_color(color, selection)

# Measurements
mcp__chemviz__pymol_measure_distance(selection1, selection2, name)
```

### Rendering
```python
# Save image with ray tracing
mcp__chemviz__pymol_save_image(filename, width, height, dpi, ray)

# Get information
mcp__chemviz__pymol_get_value(method, args)
```

---

## Specific PyMOL Commands You'll Need

### **For Bond Breaking:**
```python
# Select two atoms
select atom1, state_B and name N9 and resn ADE
select atom2, state_B and name C1' and resn A

# Remove bond between them
unbond atom1, atom2
```

### **For Positioning Fragments:**
```python
# Select fragment
select adenine_frag, state_B and resn ADE

# Translate in space (x, y, z in Angstroms)
translate [0, 5, 0], adenine_frag  # Move 5 Å along Y-axis

# Or rotate
rotate x, 45, adenine_frag  # Rotate 45° around X-axis
```

### **For Adding Atoms (OH group):**
```python
# Enter editing mode
edit state_C

# Pick the C1' atom (Ctrl+Middle-click in GUI)
# Then use Builder menu:
# - Pick "Atom" > "Oxygen"
# - Pick "Geometry" > "Tetrahedral (4)"
# - Pick "Valence" > "2"
# - Click to attach

# Then pick the new O and attach H
```

### **For Labeling:**
```python
# Label specific atom with text
label name C1' and state_B, "+1"

# Or use formal_charge property
alter name C1' and state_B, formal_charge=1
label name C1' and state_B, formal_charge
```

### **For Grid Mode:**
```python
# Enable grid
set grid_mode, 1

# Set which object goes in which slot
set_name state_A, "Substrate"
set_name state_B, "Intermediate"
set_name state_C, "Product"

# Adjust spacing
set grid_slot, 1, state_A
set grid_slot, 2, state_B
set grid_slot, 3, state_C
```

### **For Ray Tracing:**
```python
# Basic setup
bg_color white
set ray_opaque_background, 1
set ray_trace_mode, 1  # Best quality
set antialias, 2

# Render
ray 3840, 1280  # Width, height

# Save
png mechanism_3states.png, dpi=300
```

---

## Design Decisions to Make

### **Option A: Full Active Site Context**

**Each panel shows:**
- Nucleotide (substrate/intermediate/product)
- Arg fragment
- Tyr80 fragment
- Tyr123 fragment
- Glu177 fragment

**Pros:**
- Shows full structural context
- Directly maps to Visual 1 (structure)
- Complete story

**Cons:**
- More to build and position (6 hours total)
- Might be cluttered in small panel

---

### **Option B: Nucleotide Transformation Only**

**Each panel shows:**
- Just the adenine-ribose nucleotide
- In different states (intact, separated, product)

**Pros:**
- Clean, focused on chemistry
- Faster to build (3-4 hours)
- Easier to see the transformation

**Cons:**
- Missing structural context
- Viewer doesn't see Arg/Tyr role visually

**Compromise:**
- Nucleotide in panels
- Protein fragments shown FADED or as transparent surface in background
- Best of both worlds

---

### **Option C: Hybrid - One State Detailed, Others Simple**

**Panel 1 (Substrate):**
- Full detail (nucleotide + all protein fragments)

**Panels 2 & 3:**
- Just nucleotide transformation
- Protein fragments removed for clarity

**Pros:**
- Shows context in Panel 1
- Clean chemistry in Panels 2-3
- Faster than full build

---

## Color Scheme Strategy

**For consistency with Visual 1:**
- **By element** (C=gray, N=blue, O=red, P=orange)
- **Arg180 PURPLE** (matches your presentation standard)
- **Tyr sidechains:** By element or slight yellow tint (aromatic)
- **Glu177:** By element

**For charges:**
- **+1 on C1':** Bright blue or magenta text (stands out)
- Font: Large enough to read (18-24 pt equivalent)

**For bonds:**
- **Intact bond (Panel 1):** Normal stick representation
- **Broken bond (Panel 2):** Gap visible, maybe faint dashed line showing where it was
- **New bond (Panel 3):** OH-C1' clearly connected

---

## Rendering Quality Settings

**For publication quality:**
```python
# Maximum quality ray tracing
set ray_trace_mode, 1  # Quantized shading (best for chemistry)
set ray_trace_gain, 0.1  # Brightness
set ray_shadows, 1  # Enable shadows
set ray_trace_fog, 0  # No fog (clearer)

# Antialiasing
set antialias, 2  # Maximum smoothing

# Stick appearance
set stick_radius, 0.25  # Visible but not too thick
set stick_ball, 1  # Ball-and-stick (shows atoms as spheres)
set stick_ball_ratio, 1.5  # Size ratio

# Transparency (if needed)
set transparency, 0.3  # For background fragments
```

**For final render:**
```python
# High resolution
ray 3840, 1280  # 4K width, appropriate height for 3 panels
png mechanism_3states.png, dpi=300

# Or use MCP tool:
mcp__chemviz__pymol_save_image("mechanism_3states.png", width=3840, height=1280, dpi=300, ray=True)
```

---

## Troubleshooting Common Issues

### **Issue: Fragments won't move independently**
**Solution:** They need to be in separate objects or selections
```python
split_states object_name  # Splits into separate objects
# OR
create new_obj, selection  # Make selection its own object
```

### **Issue: Bond won't unbond**
**Solution:** Make sure atoms are selected correctly
```python
# Check selection
indicate atom1
indicate atom2
# Should highlight the atoms
# Then:
unbond atom1, atom2
```

### **Issue: C1' geometry stays tetrahedral**
**Solution:** Don't fight it too hard - viewer won't notice at this scale
- Carbocation sp² is ideal, but slight deviation okay
- Focus on the GAP (separation) which shows bond broke
- The + label is what matters most

### **Issue: Grid panels don't align**
**Solution:**
```python
# Reset all views
reset
# Then align
align state_B, state_A
align state_C, state_A
# Set same camera
set_view [copy view from state_A]
```

### **Issue: Labels too small**
**Solution:**
```python
set label_size, 24  # Increase font size
set label_color, blue  # Make them stand out
```

---

## What This 3D Visualization Will Look Like

**Final image (3840 x 1280 pixels):**

```
┌────────────┬────────────┬────────────┐
│  SUBSTRATE │ CARBOCATION│  PRODUCT   │
│            │            │            │
│   Tyr      │   Tyr      │   Tyr      │
│    ║       │    ║       │    ║       │
│  Adenine   │  Adenine   │  Adenine   │
│    │       │  (5Å gap)  │  (10Å away)│
│  Ribose    │  Ribose⁺   │  Ribose-OH │
│    │       │            │            │
│   Arg      │   Arg      │   Arg      │
│            │   Glu~H₂O  │   Glu      │
│            │            │            │
│  N9-C1'    │  +1 label  │  C1'-OH    │
│  intact    │  visible   │  visible   │
└────────────┴────────────┴────────────┘
```

**Annotations to add in PowerPoint:**
- Arrow above Panel 1→2: "D (dissociation)"
- Arrow above Panel 2→3: "AN (water attack)"
- Under Panel 2: "* Intermediate (~10⁻¹² s)"

---

## Why This Is Better Than Polito Figure

**Polito (2D ChemSketch review figure):**
- Standard 2D chemical notation
- Shows mechanism clearly
- Easy to understand
- **BUT:** Looks like every textbook, not original

**Your 3D PyMOL version:**
- Shows actual molecular geometry in 3D
- Shows spatial changes (separation, movement)
- Can show sp² planar geometry at C1' (geometry change visible)
- Matches style of Visual 1 (both 3D molecular graphics)
- **Original work** - demonstrates visualization skill
- **More sophisticated** - appropriate for weeder assignment

**For merit/distinction:**
The 3D version shows you can:
- Think spatially about chemistry
- Use professional molecular graphics tools
- Create publication-quality figures
- Synthesize information into new representation

This is graduate-level work, not undergraduate copying.

---

## Backup Plan (If PyMOL Build Fails)

**If molecular building is too difficult or buggy:**

**Fallback A: Use Polito Figure 2c**
- Download, crop, cite properly
- Still works, gets you "pass" easily
- Safe option

**Fallback B: Simple PowerPoint diagram**
- Three boxes with schematic notation
- "Ade-C1'" → "Ade + C1'⁺" → "Ade + C1'-OH"
- Not fancy but tells the story
- 1 hour work

**Fallback C: ChimeraX static states**
- Load nucleotide in ChimeraX
- Save three views manually positioned
- Use image editing to create gap in Panel 2
- Less elegant but achievable

**Decision point: Saturday noon**
- If PyMOL build going well → continue
- If struggling → switch to fallback
- Don't waste Saturday fighting tools

---

## Time Budgets (Realistic Estimates)

### **Full Build (Nucleotide + Protein Fragments)**
- Learning PyMOL tools: 2 hours (Friday)
- Building State A: 2 hours (Friday)
- Building States B & C: 3 hours (Saturday AM)
- Grid mode setup: 1 hour (Saturday PM)
- Ray tracing: 1 hour (Saturday PM)
- **Total: 9 hours**

### **Simplified Build (Nucleotide Only)**
- Learning PyMOL tools: 1 hour (Friday)
- Building all three states: 3 hours (Friday PM)
- Grid mode setup: 1 hour (Saturday AM)
- Ray tracing: 1 hour (Saturday AM)
- **Total: 6 hours**

### **Minimalist (Using Polito + Minor Edits)**
- Download Polito paper: 15 min
- Extract Figure 2c: 15 min
- Clean up in image editor: 30 min
- **Total: 1 hour**

---

## My Recommendation

**Start with Simplified Build (nucleotide only):**

**Why:**
- Achievable in 6 hours (Friday PM + Saturday AM)
- Original 3D work (not copying)
- Focuses on the chemistry (transformation visible)
- Lower risk than full build
- Still impressive for weeder

**If it's going well Saturday morning:**
- Add protein fragments for context
- Upgrade to full build

**If struggling:**
- Use just the nucleotide version (still good)
- Or bail to Polito figure (safe pass)

**The 3D version is worth attempting** - it's the difference between adequate and excellent.

---

## What I'll Do Friday Morning

**When you're back Friday:**

1. I'll guide you through PyMOL setup step-by-step
2. We'll test grid_mode and unbond on simple molecules
3. We'll build State A together (make sure it works)
4. Once you have one state working, you can replicate for B & C
5. I'll help troubleshoot any PyMOL weirdness

**I'll be your PyMOL expert walking you through it.**

---

## Summary (What You're Reading Now)

**The Plan:**
- Build 3D three-state mechanism in PyMOL
- Grid mode for side-by-side panels
- Ray trace for publication quality
- Original work, not copied from review

**The Scope:**
- Simplified: Nucleotide transformation only (6 hours)
- Full: Nucleotide + protein fragments (9 hours)
- Backup: Use Polito figure (1 hour)

**The Payoff:**
- Merit/distinction quality (original, sophisticated)
- Demonstrates visualization skills
- Perfect complement to ChimeraX structure (Visual 1)
- Tells complete story in 3D

**The Timeline:**
- Friday afternoon: Learn and build State A
- Saturday morning: Build States B & C, render
- Saturday evening: PowerPoint integration
- Sunday: Buffer/practice

**The Safety Net:**
- Decision point Saturday noon
- Can switch to Polito if needed
- Multiple backup options

---

**Everything is documented. Close this session, ace your stats test Thursday, and come back Friday morning ready to build some awesome 3D mechanism states.**

**See you Friday!**

---

**End of PyMOL Guide**
