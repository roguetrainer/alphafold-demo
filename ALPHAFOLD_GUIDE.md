# AlphaFold "Hello World" Guide

## What is AlphaFold?

AlphaFold is a deep learning system developed by DeepMind that predicts protein 3D structures from amino acid sequences with remarkable accuracy. It revolutionized structural biology by making structure prediction accessible to anyone with a protein sequence.

## The "Hello World" for AlphaFold

The simplest AlphaFold workflow:

1. **Input**: A protein sequence (e.g., "MLSDEDFKAVFGMTRSAFANLPLWKQQNLKKEKGLF")
2. **Process**: AlphaFold predicts the 3D structure
3. **Output**: PDB file with coordinates + confidence scores (pLDDT)

## Three Ways to Use AlphaFold

### 🥇 Option 1: ColabFold (RECOMMENDED FOR BEGINNERS)

**Easiest way to get started - no installation needed!**

1. Open: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb
2. Click "Runtime" → "Run all"
3. Paste your sequence when prompted
4. Wait 5-20 minutes
5. Download your predicted structure!

**Pros:**
- Free GPU access
- No installation
- Works immediately
- User-friendly interface

**Cons:**
- Requires Google account
- Limited to Google Colab runtime limits
- Internet connection required

### 🥈 Option 2: LocalColabFold

**For local installations:**

```bash
# Install via conda
conda create -n colabfold python=3.10
conda activate colabfold
conda install -c conda-forge colabfold

# Run prediction
colabfold_batch your_sequences.fasta output_directory/
```

**Pros:**
- Run locally with your GPU
- No runtime limits
- Can batch process many sequences

**Cons:**
- Requires local GPU (or slow on CPU)
- Installation complexity
- ~100GB disk space for databases

### 🥉 Option 3: Full AlphaFold2 Installation

**For advanced users/high-throughput:**

Only recommended if you need:
- Custom modifications to AlphaFold
- Integration into larger pipelines
- Maximum control

**Requirements:**
- GPU with 16GB+ VRAM
- ~2TB disk space for genetic databases
- Linux system
- Significant setup time

## Understanding AlphaFold Outputs

### 1. PDB Structure File
Standard format containing atom coordinates:
```
ATOM      1  N   MET A   1      -8.901   4.127  -0.555  1.00 92.03
ATOM      2  CA  MET A   1      -8.608   3.135  -1.618  1.00 92.03
...
```

### 2. pLDDT Confidence Scores (0-100)
Per-residue confidence metric:
- **>90**: Very high confidence (dark green)
- **70-90**: Confident (light green/yellow)
- **50-70**: Low confidence (orange)
- **<50**: Very low confidence (red)

### 3. PAE (Predicted Aligned Error)
Shows confidence in relative position between residues:
- Important for multi-domain proteins
- Helps identify domain boundaries
- Low PAE = high confidence in relative positions

### 4. Multiple Models
AlphaFold typically generates 5 models:
- Ranked by confidence
- Model 1 is usually best
- Variation shows uncertainty

## Example Use Case: Villin Headpiece

```python
# Simple protein sequence (36 residues)
sequence = "MLSDEDFKAVFGMTRSAFANLPLWKQQNLKKEKGLF"

# Properties:
# - Small fast-folding protein
# - Predominantly alpha-helical
# - Well-studied experimentally
# - Good "hello world" test case
```

## What Makes a Good Test Case?

For your first AlphaFold predictions, choose proteins that are:

1. **Small** (50-300 residues)
   - Faster predictions
   - Easier to visualize
   - Lower computational requirements

2. **Single domain**
   - More reliable predictions
   - Clearer interpretation

3. **Known structure** (optional)
   - Validate AlphaFold accuracy
   - Learn what good predictions look like

## Common Pitfalls

### ❌ Don't predict:
- Intrinsically disordered proteins/regions (low pLDDT expected)
- Proteins with extensive post-translational modifications
- Membrane proteins (without special considerations)
- Very large proteins (>2000 residues) on free resources

### ✅ Do predict:
- Globular proteins
- Enzymes
- Protein domains
- Orthologues of known proteins

## Visualizing Results

### In Python:
```python
from Bio.PDB import PDBParser
import py3Dmol

# Load structure
parser = PDBParser()
structure = parser.get_structure('protein', 'predicted_structure.pdb')

# Visualize with py3Dmol
view = py3Dmol.view(width=800, height=600)
with open('predicted_structure.pdb') as f:
    view.addModel(f.read(), 'pdb')
view.setStyle({'cartoon': {'color': 'spectrum'}})
view.zoomTo()
view.show()
```

### Other Tools:
- **PyMOL**: Professional visualization (free educational license)
- **ChimeraX**: Free, powerful, user-friendly
- **VMD**: Great for molecular dynamics
- **Mol***: Web-based, modern interface

## Advanced Topics

### Multiple Sequence Alignments (MSAs)
AlphaFold uses evolutionary information:
- Searches databases for related sequences
- More homologs = better predictions
- Orphan proteins (no homologs) harder to predict

### Template Structures
Uses known structures as guides:
- Helps prediction accuracy
- Particularly useful for homologs

### Relaxation
AlphaFold optionally refines structures using:
- AMBER force field
- Energy minimization
- Improves geometry slightly

## Real-World Applications

1. **Drug Discovery**: Finding binding pockets
2. **Protein Engineering**: Designing variants
3. **Understanding Disease**: Structural effects of mutations
4. **Evolutionary Biology**: Comparing across species
5. **Synthetic Biology**: Designing new proteins

## Next Steps

1. Start with ColabFold on a simple protein
2. Try predicting a protein relevant to your research
3. Compare predictions with experimental structures (if available)
4. Explore protein-protein interaction predictions (AlphaFold-Multimer)
5. Consider integrating into your workflow

## Resources

- **AlphaFold Database**: https://alphafold.ebi.ac.uk/
  - Pre-computed structures for millions of proteins
  
- **ColabFold**: https://github.com/sokrypton/ColabFold
  - User-friendly interface
  
- **AlphaFold Paper**: Nature (2021)
  - Original methodology
  
- **Protein Data Bank**: https://www.rcsb.org/
  - Experimental structures for validation

## Questions?

**Q: How accurate is AlphaFold?**
A: For single-domain proteins with good MSAs, often near-experimental accuracy (RMSD < 2Å). Always check pLDDT scores.

**Q: Can it predict protein-protein interactions?**
A: Yes! Use AlphaFold-Multimer for complexes.

**Q: How long does prediction take?**
A: 5-60 minutes depending on sequence length and whether you have GPU access.

**Q: Is it free?**
A: Yes! Both ColabFold and the AlphaFold code are free and open-source.

**Q: What about proteins without homologs?**
A: Predictions are less reliable but still useful. Check pLDDT carefully.
