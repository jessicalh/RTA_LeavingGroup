# Installing BLAS for Local PySCF

## The Problem
PySCF requires BLAS (Basic Linear Algebra Subprograms) for matrix operations.
Windows doesn't have it by default.

## Solutions (Pick One)

### Option 1: Install Intel MKL (Easiest)
```bash
# In your micromamba environment
./Library/bin/micromamba.exe install -n psi4_env -c conda-forge mkl mkl-service
./Library/bin/micromamba.exe run -n psi4_env pip install pyscf
```

**Why:** MKL is Intel's optimized BLAS, conda-forge has pre-built binaries

### Option 2: Install OpenBLAS
```bash
./Library/bin/micromamba.exe install -n psi4_env -c conda-forge openblas
./Library/bin/micromamba.exe run -n psi4_env pip install pyscf
```

**Why:** Open-source BLAS implementation

### Option 3: Pre-built PySCF Binary (If Available)
```bash
# Check if pyscf-binary exists
./Library/bin/micromamba.exe search pyscf
# If found:
./Library/bin/micromamba.exe install -n psi4_env pyscf
```

## After BLAS Installed

Test PySCF:
```python
from pyscf import gto, scf

mol = gto.M(atom='H 0 0 0; H 0 0 0.74', basis='6-31g')
mf = scf.RHF(mol).run()
print(f"H2 energy: {mf.e_tot}")
```

If this works, you have PySCF ready for local DFT!

## Why This Matters
- PySCF locally = fast DFT without cloud
- Can run anytime, no internet needed
- Integrate into automated workflows
- Good for future projects

## Current Workarounds
- **Colab:** Has BLAS pre-installed, PySCF works immediately
- **ORCA:** Doesn't need BLAS (standalone binary)

---

**Try MKL installation when you have time - it's useful for many scientific Python packages.**
