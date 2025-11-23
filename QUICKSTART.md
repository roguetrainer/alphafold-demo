# Quick Start Guide

Get up and running with AlphaFold Examples in 5 minutes!

## 🚀 Ultra-Fast Setup (3 commands)

```bash
git clone https://github.com/yourusername/alphafold-examples.git
cd alphafold-examples
./setup.sh
```

That's it! The script handles everything.

## 🎯 First Run

```bash
# Activate environment
source venv/bin/activate

# Run demo
python alphafold_hello_world_complete.py
```

**Output**: Console analysis + `alphafold_hello_world.png` visualization

## 📓 Interactive Notebook

```bash
jupyter notebook alphafold_examples.ipynb
```

Click through 5 examples with live code!

## 💡 Quick Examples

### 1. Analyze Any Sequence

```python
from Bio.SeqUtils.ProtParam import ProteinAnalysis

sequence = "MLSDEDFKAVFGMTRSAFANLPLWKQQNLKKEKGLF"
analysis = ProteinAnalysis(sequence)

print(f"Length: {len(sequence)}")
print(f"MW: {analysis.molecular_weight():.1f} Da")
print(f"pI: {analysis.isoelectric_point():.2f}")
```

### 2. Generate Structure

```python
from alphafold_hello_world_complete import generate_alpha_helix

# Create a helix
coords = generate_alpha_helix(n_residues=20)
print(f"Generated {len(coords)} residues")
```

### 3. Visualize

```python
from alphafold_hello_world_complete import plot_structure_3d
import matplotlib.pyplot as plt

plot_structure_3d(coords, title="My Protein")
plt.show()
```

## 🎓 What to Try Next

1. **Modify examples** - Change sequences, structures
2. **Real AlphaFold** - Use [ColabFold](https://colab.research.google.com/github/sokrypton/ColabFold)
3. **Compare structures** - Load PDB files, calculate RMSD
4. **Quality assessment** - Analyze pLDDT scores

## 📚 Documentation

- `README.md` - Full documentation
- `ALPHAFOLD_GUIDE.md` - Comprehensive guide
- `alphafold_examples.ipynb` - Interactive tutorial

## 🆘 Troubleshooting

### Python version error
```bash
# Check version
python3 --version  # Need 3.8+

# Use specific version
python3.10 -m venv venv
```

### Import errors
```bash
# Reinstall dependencies
source venv/bin/activate
pip install -r requirements.txt
```

### Visualization not showing
```bash
# For Jupyter
%matplotlib inline

# For scripts
import matplotlib
matplotlib.use('Agg')  # For saving files
```

## 🎯 Real AlphaFold (No Installation)

**Easiest way to predict real structures:**

1. Open: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb
2. Click "Runtime" → "Run all"
3. Paste your sequence
4. Wait 10-20 minutes
5. Download predicted structure!

**Free, no installation, just works!**

## 🔗 Quick Links

- [ColabFold](https://colab.research.google.com/github/sokrypton/ColabFold) - Free predictions
- [AlphaFold DB](https://alphafold.ebi.ac.uk/) - Pre-computed structures
- [PDB](https://www.rcsb.org/) - Experimental structures
- [Biopython Docs](https://biopython.org/wiki/Documentation) - Python library

## 💻 Common Commands

```bash
# Activate environment
source venv/bin/activate

# Run main demo
python alphafold_hello_world_complete.py

# Start Jupyter
jupyter notebook

# Run specific example
python -c "from alphafold_hello_world_complete import analyze_sequence; analyze_sequence('MLSDEDFK')"

# Deactivate environment
deactivate
```

## 🎉 You're Ready!

Start with the Jupyter notebook for interactive learning, then explore the Python scripts for production use.

**Questions?** Check README.md or open an issue on GitHub.

Happy protein structure prediction! 🧬
