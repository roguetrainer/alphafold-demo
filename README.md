# AlphaFold Examples: From Basics to Applications

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

Complete practical guide to AlphaFold protein structure prediction with working code examples, visualizations, and quality assessment frameworks.

![AF](./AlphaFold.png)

## 🎯 Overview

This repository provides a "Hello World" for AlphaFold - five practical examples demonstrating protein structure prediction, mutation analysis, binding site identification, and quality assessment. Perfect for computational biologists, drug discovery researchers, and anyone interested in AI-driven structural biology.

**Note**: This project uses synthetic/idealized structures for demonstration. For real predictions, use [ColabFold](https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb).

![AF](./alphafold_hello_world.png]

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/alphafold-examples.git
cd alphafold-examples

# Run setup script
chmod +x setup.sh
./setup.sh

# Activate virtual environment
source venv/bin/activate

# Run the demo
python alphafold_hello_world_complete.py

# Or launch Jupyter notebook
jupyter notebook alphafold_examples.ipynb
```

## 📋 What's Included

### Scripts

- **`alphafold_hello_world_complete.py`** - Complete demonstration with all examples
- **`alphafold_examples.ipynb`** - Interactive Jupyter notebook with 5 detailed examples
- **`ALPHAFOLD_GUIDE.md`** - Comprehensive guide from beginner to advanced

### Examples

1. **Basic Structure Prediction** - Sequence analysis, structure generation, visualization
2. **Mutation Analysis** - Compare wild-type vs mutant proteins, RMSD calculations
3. **Protein Family Comparison** - Analyze homologous proteins, identify conserved regions
4. **Binding Site Prediction** - Identify drug binding pockets, geometric analysis
5. **Quality Assessment** - pLDDT analysis, backbone geometry, prediction reliability

## 🔬 Example Output

### Structure Visualization
```
Sequence: MLSDEDFKAVFGMTRSAFANLPLWKQQNLKKEKGLF
Length: 36 residues
Average pLDDT: 85.3 (High confidence)
```

### Quality Metrics
- 3D structure colored by confidence
- Per-residue pLDDT scores
- Contact/distance maps
- Backbone geometry analysis
- Mutation impact assessment

## 📦 Requirements

- Python 3.8+
- NumPy
- Matplotlib
- Biopython
- SciPy
- Jupyter (optional, for notebooks)

See `requirements.txt` for complete list with versions.

## 🛠️ Installation

### Option 1: Automated Setup (Recommended)

```bash
./setup.sh
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Verify the installation
- Generate test output

### Option 2: Manual Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
python alphafold_hello_world_complete.py
```

### Option 3: Conda

```bash
conda create -n alphafold-examples python=3.10
conda activate alphafold-examples
pip install -r requirements.txt
```

## 💻 Usage

### Running the Complete Demo

```bash
python alphafold_hello_world_complete.py
```

Output:
- Console analysis of sequence and structure
- Visualization saved to `alphafold_hello_world.png`
- Complete summary with next steps

### Interactive Jupyter Notebook

```bash
jupyter notebook alphafold_examples.ipynb
```

The notebook includes:
- Step-by-step explanations
- Interactive visualizations
- Editable code cells
- Complete working examples

### Using as a Library

```python
from alphafold_hello_world_complete import (
    generate_alpha_helix,
    analyze_sequence,
    plot_structure_3d
)

# Generate a helix
coords = generate_alpha_helix(n_residues=20)

# Analyze a sequence
from Bio.SeqUtils.ProtParam import ProteinAnalysis
sequence = "MLSDEDFKAVFGMTRSAFANLPLWKQQNLKKEKGLF"
analysis = ProteinAnalysis(sequence)
print(f"Molecular weight: {analysis.molecular_weight():.1f} Da")
```

## 📊 Example 1: Basic Structure Prediction

```python
# Define protein sequence
sequence = "MLSDEDFKAVFGMTRSAFANLPLWKQQNLKKEKGLF"

# Analyze sequence
analysis = ProteinAnalysis(sequence)
print(f"Length: {len(sequence)} residues")
print(f"Molecular Weight: {analysis.molecular_weight():.1f} Da")

# Generate structure (in real workflow, this is AlphaFold prediction)
coords = generate_synthetic_structure(sequence)
plddt_scores = calculate_plddt(coords)

# Visualize
plot_structure_3d(coords, plddt_scores)
```

## 📊 Example 2: Mutation Analysis

```python
# Compare wild-type and mutant
wt_coords = generate_structure(wt_sequence)
mut_coords = generate_structure(mut_sequence)

# Calculate RMSD
rmsd = calculate_rmsd(wt_coords, mut_coords)
print(f"RMSD: {rmsd:.2f} Å")

# Visualize comparison
plot_mutation_comparison(wt_coords, mut_coords)
```

## 🎓 Learning Path

### For Beginners
1. Read `ALPHAFOLD_GUIDE.md` - comprehensive introduction
2. Run `alphafold_hello_world_complete.py` - see complete workflow
3. Explore `alphafold_examples.ipynb` - interactive learning

### For Intermediate Users
1. Modify examples for your own proteins
2. Experiment with different secondary structure combinations
3. Try real AlphaFold via [ColabFold](https://colab.research.google.com/github/sokrypton/ColabFold)

### For Advanced Users
1. Integrate quality assessment into your pipelines
2. Use AlphaFold-Multimer for protein complexes
3. Combine with molecular dynamics simulations
4. Explore quantum computing applications for binding calculations

## 🔗 Real AlphaFold Usage

This repository demonstrates concepts with synthetic structures. For actual predictions:

### ColabFold (Easiest)
- URL: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb
- Free GPU access
- No installation needed
- 5-20 minute predictions

### LocalColabFold
```bash
conda install -c conda-forge colabfold
colabfold_batch sequences.fasta output_dir/
```

### AlphaFold2 (Advanced)
- Requires GPU, ~2TB databases
- Full installation guide: https://github.com/deepmind/alphafold

## 📈 Applications

### Drug Discovery
- Identify binding pockets
- Analyze mutation effects on drug resistance
- Structure-based drug design

### Protein Engineering
- Design new proteins with specific functions
- Optimize enzyme activity
- Improve protein stability

### Disease Research
- Understand pathogenic mutations
- Study protein misfolding diseases
- Identify therapeutic targets

### Synthetic Biology
- Design novel biomolecules
- Engineer metabolic pathways
- Create biosensors

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Areas for Contribution
- Additional example use cases
- Integration with real AlphaFold outputs
- Performance optimizations
- Additional visualization methods
- Documentation improvements

## 📚 Resources

### AlphaFold & ColabFold
- [AlphaFold Paper](https://www.nature.com/articles/s41586-021-03819-2) - Nature (2021)
- [AlphaFold GitHub](https://github.com/deepmind/alphafold)
- [ColabFold GitHub](https://github.com/sokrypton/ColabFold)
- [AlphaFold Database](https://alphafold.ebi.ac.uk/)

### Structural Biology
- [Protein Data Bank (PDB)](https://www.rcsb.org/)
- [UniProt](https://www.uniprot.org/)
- [SWISS-MODEL](https://swissmodel.expasy.org/)

### Visualization Tools
- [PyMOL](https://pymol.org/)
- [ChimeraX](https://www.cgl.ucsf.edu/chimerax/)
- [VMD](https://www.ks.uiuc.edu/Research/vmd/)
- [Mol*](https://molstar.org/)

### Python Libraries
- [Biopython](https://biopython.org/)
- [MDAnalysis](https://www.mdanalysis.org/)
- [ProDy](http://prody.csb.pitt.edu/)

## 📝 Citation

If you use this code in your research, please cite:

```bibtex
@software{alphafold_examples,
  author = {Your Name},
  title = {AlphaFold Examples: From Basics to Applications},
  year = {2024},
  url = {https://github.com/yourusername/alphafold-examples}
}
```

And the original AlphaFold paper:

```bibtex
@article{jumper2021highly,
  title={Highly accurate protein structure prediction with AlphaFold},
  author={Jumper, John and Evans, Richard and Pritzel, Alexander and others},
  journal={Nature},
  volume={596},
  number={7873},
  pages={583--589},
  year={2021},
  publisher={Nature Publishing Group}
}
```

## ⚖️ License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### Third-Party Licenses
- AlphaFold: Apache 2.0
- Biopython: Biopython License Agreement
- Matplotlib: PSF-based license

## 👤 Author

**Ian Hiskens**
- Background: Quantum Computing, Financial Engineering, Theoretical Physics
- LinkedIn: [linkedin.com/in/ianhiskens](https://www.linkedin.com/in/ianhiskens)
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- DeepMind for AlphaFold
- Sergey Ovchinnikov for ColabFold
- Biopython developers
- The structural biology community

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/alphafold-examples/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/alphafold-examples/discussions)
- **Email**: your.email@example.com

## 🗺️ Roadmap

- [ ] Integration with real AlphaFold outputs
- [ ] AlphaFold-Multimer examples
- [ ] Molecular dynamics integration
- [ ] PAE (Predicted Aligned Error) analysis
- [ ] Web interface for visualizations
- [ ] Docker container for easy deployment
- [ ] CI/CD pipeline
- [ ] Additional example proteins

## ⚠️ Disclaimer

This is an educational project demonstrating AlphaFold concepts with synthetic structures. For production use:
- Use official AlphaFold or ColabFold for real predictions
- Validate predictions against experimental data when possible
- Consider prediction confidence (pLDDT) scores carefully
- Consult with structural biologists for critical applications

## 📊 Project Statistics

- **Examples**: 5 complete use cases
- **Code Lines**: ~1000+ Python
- **Documentation**: Comprehensive guides
- **Visualizations**: 15+ plot types
- **Dependencies**: Minimal, well-maintained

---

**Last Updated**: November 2024

**Status**: ✅ Active Development

**Python Version**: 3.8+ | 3.9 | 3.10 | 3.11 | 3.12

Made with ❤️ for the computational biology community
