# QUICK REFERENCE CARD - Ricin Mechanism Slide

**Deadline:** Monday | **Time Budget:** 9-12 hours Fri-Sat

---

## Timeline

**Friday PM:** Learn PyMOL + Build State A (4 hours)
**Saturday AM:** Build States B & C (3 hours)
**Saturday PM:** Grid mode + ray trace (2 hours)
**Saturday Eve:** PowerPoint + practice (2 hours)
**Sunday:** Buffer

---

## File Roadmap

1. **MASTER_PROJECT_SUMMARY.md** - Start here Friday
2. **FINAL_SLIDE_PLAN.md** - The story and script
3. **PYMOL_3D_MECHANISM_GUIDE.md** - PyMOL workflow
4. **ricin_mechanism_detailed_with_cites.md** - Mechanism understanding

---

## ChimeraX - Friday Morning (5 min)

```bash
color #1:180 purple
save visual1_structure.png width 3840 height 2160 supersample 3
```
**Done. Don't touch again.**

---

## PyMOL - Friday/Saturday

### Setup
```python
mcp__chemviz__pymol_load_structure("430D", "nuc", "pdb")
mcp__chemviz__pymol_execute_command("select res9, chain A and resi 9")
mcp__chemviz__pymol_execute_command("create substrate, res9")
```

### Break Bond (State B)
```python
mcp__chemviz__pymol_execute_command("create intermediate, substrate")
mcp__chemviz__pymol_execute_command("unbond name N9, name C1'")
mcp__chemviz__pymol_execute_command("translate [0,5,0], resn ADE")
mcp__chemviz__pymol_execute_command("label name C1', '+1'")
```

### Grid Mode
```python
mcp__chemviz__pymol_execute_command("set grid_mode, 1")
```

### Ray Trace
```python
mcp__chemviz__pymol_save_image("mechanism_3states.png", width=3840, height=1280, dpi=300, ray=True)
```

---

## The 60-Second Script

**0-20s:** Leaving group activation (structure + arrows)
**20-40s:** Carbocation intermediate (mechanism panels)
**40-60s:** Consequence (220/min → toxicity → lifecycle)

---

## Backup Plan

**If PyMOL fails by Saturday noon:**
→ Use Polito 2019 Figure 2c
→ Download: https://www.mdpi.com/2072-6651/11/6/324
→ Cite: "Adapted from Polito et al. 2019"
→ Still pass, just less impressive

---

## Citations for Slide

**Bottom of slide:**
"Mechanism: Berti et al. 2000 (JACS), Polito et al. 2019 (Toxins), Ho et al. 2009 (PNAS)"

---

## Zotero Papers (All Ready)

- Berti 2000 (KIE) - CZJFJBMT
- Ho 2009 (leaving group) - VJ5WGUQM
- Polito 2019 (review) - 4VTA372D
- Frankel 1990 (mutagenesis) - DTWJIAIQ
- Carra 2007 (2p8n) - T6XUTVFS
- Plus 6 more supporting papers

---

## Decision Points

**Friday 5 PM:** State A done? → Yes: continue | No: simplify
**Saturday Noon:** All states done? → Yes: render | No: backup plan
**Saturday 6 PM:** Slide done? → Yes: practice | No: finish Sunday AM

---

**You've got this. See you Friday morning.**
