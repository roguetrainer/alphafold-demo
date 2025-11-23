#!/usr/bin/env python3
"""
AlphaFold "Hello World" - Complete Demonstration

This shows the essential AlphaFold workflow with a synthetic example.
In practice, you'd use ColabFold or AlphaFold2 for actual predictions.
"""

import numpy as np
import matplotlib.pyplot as plt
from Bio.SeqUtils.ProtParam import ProteinAnalysis

# Example: Villin Headpiece subdomain - classic small protein
VILLIN_SEQUENCE = "MLSDEDFKAVFGMTRSAFANLPLWKQQNLKKEKGLF"

def generate_alpha_helix(n_residues=20, start_pos=np.array([0, 0, 0])):
    """
    Generate ideal alpha helix coordinates
    Classic helix parameters: 3.6 residues/turn, 5.4Å pitch
    """
    coords = []
    for i in range(n_residues):
        # Alpha helix: rise per residue = 1.5Å, rotation = 100°
        z = i * 1.5
        angle = np.radians(i * 100)
        x = 2.3 * np.cos(angle)  # radius ~2.3Å
        y = 2.3 * np.sin(angle)
        coords.append(start_pos + np.array([x, y, z]))
    return np.array(coords)

def generate_beta_strand(n_residues=8, start_pos=np.array([0, 0, 0]), direction=1):
    """
    Generate beta strand coordinates
    Extended conformation: ~3.3Å between residues
    """
    coords = []
    for i in range(n_residues):
        x = start_pos[0] + direction * i * 3.3
        y = start_pos[1] + ((-1) ** i) * 0.3  # slight zig-zag
        z = start_pos[2]
        coords.append(np.array([x, y, z]))
    return np.array(coords)

def generate_synthetic_structure(sequence):
    """
    Generate a synthetic protein structure
    Villin headpiece is predominantly alpha-helical
    """
    # Generate three helices (simplified villin topology)
    helix1 = generate_alpha_helix(n_residues=10, start_pos=np.array([0, 0, 0]))
    
    # Add a loop/turn
    loop = np.array([
        [5, 5, 15],
        [8, 8, 16],
        [10, 10, 17]
    ])
    
    helix2 = generate_alpha_helix(n_residues=12, start_pos=np.array([10, 8, 18]))
    
    # Short turn
    turn = np.array([
        [15, 12, 36],
        [16, 14, 37]
    ])
    
    helix3 = generate_alpha_helix(n_residues=9, start_pos=np.array([15, 15, 38]))
    
    # Combine all segments
    ca_coords = np.vstack([helix1, loop, helix2, turn, helix3])
    
    return ca_coords

def analyze_sequence(sequence):
    """Analyze protein sequence properties"""
    analysis = ProteinAnalysis(sequence)
    
    print("=" * 70)
    print("STEP 1: SEQUENCE ANALYSIS")
    print("=" * 70)
    print(f"Sequence: {sequence}")
    print(f"Length: {len(sequence)} amino acids")
    print(f"Molecular Weight: {analysis.molecular_weight():.2f} Da")
    print(f"Isoelectric Point: {analysis.isoelectric_point():.2f}")
    print(f"Instability Index: {analysis.instability_index():.2f}")
    print(f"  (< 40 = stable, > 40 = unstable)")
    print(f"Aromaticity: {analysis.aromaticity():.3f}")
    
    # Secondary structure prediction
    ss = analysis.secondary_structure_fraction()
    print(f"\nPredicted Secondary Structure:")
    print(f"  Helix: {ss[0]*100:.1f}%")
    print(f"  Turn: {ss[1]*100:.1f}%")
    print(f"  Sheet: {ss[2]*100:.1f}%")
    
    # Amino acid composition
    aa_comp = analysis.amino_acids_percent
    print(f"\nTop 5 Amino Acids:")
    sorted_aa = sorted(aa_comp.items(), key=lambda x: x[1], reverse=True)[:5]
    for aa, percent in sorted_aa:
        print(f"  {aa}: {percent*100:.1f}%")
    print()

def simulate_alphafold_prediction(sequence):
    """
    Simulate what AlphaFold does (extremely simplified)
    
    Real AlphaFold:
    1. Searches databases for similar sequences (MSA)
    2. Searches for template structures
    3. Runs neural network to predict structure
    4. Returns coordinates + confidence scores (pLDDT)
    """
    print("=" * 70)
    print("STEP 2: STRUCTURE PREDICTION (Simulated)")
    print("=" * 70)
    print("In real AlphaFold, this involves:")
    print("  1. Multiple Sequence Alignment (MSA) generation")
    print("  2. Template search in PDB database")
    print("  3. Neural network prediction (~20-60 minutes on GPU)")
    print("  4. Structure refinement")
    print()
    print("Generating synthetic structure for demonstration...")
    
    ca_coords = generate_synthetic_structure(sequence)
    
    # Simulate confidence scores (pLDDT: per-residue confidence 0-100)
    # Real AlphaFold provides these
    plddt_scores = np.random.uniform(70, 95, len(ca_coords))
    
    print(f"✓ Structure predicted!")
    print(f"  Residues: {len(ca_coords)}")
    print(f"  Average pLDDT: {np.mean(plddt_scores):.1f}")
    print(f"  (pLDDT > 90 = very high confidence)")
    print()
    
    return ca_coords, plddt_scores

def analyze_structure(ca_coords):
    """Analyze structural properties"""
    print("=" * 70)
    print("STEP 3: STRUCTURE ANALYSIS")
    print("=" * 70)
    
    # Calculate center of mass
    center = np.mean(ca_coords, axis=0)
    
    # Radius of gyration (measure of compactness)
    distances = np.linalg.norm(ca_coords - center, axis=1)
    rg = np.sqrt(np.mean(distances**2))
    
    # End-to-end distance
    end_to_end = np.linalg.norm(ca_coords[-1] - ca_coords[0])
    
    print(f"Number of residues: {len(ca_coords)}")
    print(f"Center of mass: ({center[0]:.2f}, {center[1]:.2f}, {center[2]:.2f}) Å")
    print(f"Radius of gyration: {rg:.2f} Å")
    print(f"End-to-end distance: {end_to_end:.2f} Å")
    print()
    
    # Backbone distances (should be ~3.8Å for ideal geometry)
    bb_distances = np.linalg.norm(np.diff(ca_coords, axis=0), axis=1)
    print(f"Backbone CA-CA distances:")
    print(f"  Mean: {np.mean(bb_distances):.2f} Å (ideal ~3.8Å)")
    print(f"  Std:  {np.std(bb_distances):.2f} Å")
    print()

def create_visualizations(ca_coords, plddt_scores, sequence):
    """Create comprehensive visualizations"""
    print("=" * 70)
    print("STEP 4: VISUALIZATION")
    print("=" * 70)
    
    fig = plt.figure(figsize=(16, 12))
    
    # 1. 3D structure
    ax1 = fig.add_subplot(2, 3, 1, projection='3d')
    scatter = ax1.scatter(ca_coords[:, 0], ca_coords[:, 1], ca_coords[:, 2],
                         c=plddt_scores, cmap='RdYlGn', s=50, vmin=0, vmax=100)
    ax1.plot(ca_coords[:, 0], ca_coords[:, 1], ca_coords[:, 2], 
             'gray', alpha=0.3, linewidth=1)
    ax1.set_xlabel('X (Å)', fontsize=10)
    ax1.set_ylabel('Y (Å)', fontsize=10)
    ax1.set_zlabel('Z (Å)', fontsize=10)
    ax1.set_title('3D Structure\n(colored by pLDDT confidence)', fontsize=11, fontweight='bold')
    plt.colorbar(scatter, ax=ax1, label='pLDDT Score', shrink=0.6)
    
    # 2. XY projection
    ax2 = fig.add_subplot(2, 3, 2)
    ax2.plot(ca_coords[:, 0], ca_coords[:, 1], 'o-', linewidth=2, markersize=5)
    ax2.set_xlabel('X (Å)', fontsize=10)
    ax2.set_ylabel('Y (Å)', fontsize=10)
    ax2.set_title('XY Projection', fontsize=11, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.axis('equal')
    
    # 3. Backbone distances
    ax3 = fig.add_subplot(2, 3, 3)
    bb_distances = np.linalg.norm(np.diff(ca_coords, axis=0), axis=1)
    ax3.plot(range(len(bb_distances)), bb_distances, 'o-', linewidth=2, markersize=4)
    ax3.axhline(y=3.8, color='red', linestyle='--', linewidth=2, label='Ideal α-helix (3.8Å)')
    ax3.axhline(y=3.3, color='blue', linestyle='--', linewidth=2, label='Ideal β-strand (3.3Å)')
    ax3.set_xlabel('Residue Number', fontsize=10)
    ax3.set_ylabel('CA-CA Distance (Å)', fontsize=10)
    ax3.set_title('Backbone Distances', fontsize=11, fontweight='bold')
    ax3.legend(fontsize=8)
    ax3.grid(True, alpha=0.3)
    ax3.set_ylim([0, 10])
    
    # 4. Contact map
    ax4 = fig.add_subplot(2, 3, 4)
    n_res = len(ca_coords)
    contact_map = np.zeros((n_res, n_res))
    for i in range(n_res):
        for j in range(n_res):
            contact_map[i, j] = np.linalg.norm(ca_coords[i] - ca_coords[j])
    
    im = ax4.imshow(contact_map, cmap='viridis_r', aspect='auto', vmin=0, vmax=30)
    ax4.set_xlabel('Residue Number', fontsize=10)
    ax4.set_ylabel('Residue Number', fontsize=10)
    ax4.set_title('CA Distance Map', fontsize=11, fontweight='bold')
    plt.colorbar(im, ax=ax4, label='Distance (Å)', shrink=0.8)
    
    # 5. pLDDT confidence scores
    ax5 = fig.add_subplot(2, 3, 5)
    colors = ['red' if s < 70 else 'orange' if s < 90 else 'green' for s in plddt_scores]
    ax5.bar(range(len(plddt_scores)), plddt_scores, color=colors, alpha=0.7)
    ax5.axhline(y=90, color='green', linestyle='--', label='Very high (>90)')
    ax5.axhline(y=70, color='orange', linestyle='--', label='Confident (>70)')
    ax5.set_xlabel('Residue Number', fontsize=10)
    ax5.set_ylabel('pLDDT Score', fontsize=10)
    ax5.set_title('Per-Residue Confidence (pLDDT)', fontsize=11, fontweight='bold')
    ax5.set_ylim([0, 100])
    ax5.legend(fontsize=8)
    ax5.grid(True, alpha=0.3, axis='y')
    
    # 6. Ramachandran-style plot (simplified - just showing distribution)
    ax6 = fig.add_subplot(2, 3, 6)
    # Calculate "pseudo" phi/psi angles from CA coords
    angles = []
    for i in range(1, len(ca_coords)-1):
        v1 = ca_coords[i] - ca_coords[i-1]
        v2 = ca_coords[i+1] - ca_coords[i]
        # Simplified angle calculation
        angle = np.arctan2(v2[1], v2[0]) - np.arctan2(v1[1], v1[0])
        angles.append(np.degrees(angle))
    
    ax6.hist(angles, bins=20, alpha=0.7, color='steelblue', edgecolor='black')
    ax6.set_xlabel('Pseudo-dihedral Angle (°)', fontsize=10)
    ax6.set_ylabel('Count', fontsize=10)
    ax6.set_title('Backbone Angle Distribution', fontsize=11, fontweight='bold')
    ax6.grid(True, alpha=0.3, axis='y')
    
    plt.suptitle(f'AlphaFold Analysis: Villin Headpiece ({len(sequence)} residues)', 
                 fontsize=14, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    output_file = "/mnt/user-data/outputs/alphafold_hello_world.png"
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Visualizations saved to: {output_file}")
    print()

def print_summary():
    """Print summary and next steps"""
    print("=" * 70)
    print("SUMMARY: AlphaFold 'Hello World'")
    print("=" * 70)
    print()
    print("What we demonstrated:")
    print("  ✓ Sequence analysis (length, properties, composition)")
    print("  ✓ Structure prediction workflow (simulated)")
    print("  ✓ Structural analysis (geometry, distances, compactness)")
    print("  ✓ Confidence scoring (pLDDT)")
    print("  ✓ Multiple visualization types")
    print()
    print("To use REAL AlphaFold:")
    print()
    print("  Option 1: ColabFold (EASIEST - No installation needed)")
    print("    → https://colab.research.google.com/github/sokrypton/ColabFold")
    print("    → Free GPU, runs in Google Colab")
    print("    → Just paste your sequence!")
    print()
    print("  Option 2: LocalColabFold (Local installation)")
    print("    → Install: conda install -c conda-forge colabfold")
    print("    → Run: colabfold_batch sequence.fasta output_dir/")
    print()
    print("  Option 3: AlphaFold2 (Full installation)")
    print("    → Requires: GPU, databases (~2TB), complex setup")
    print("    → Best for: High-throughput, custom workflows")
    print()
    print("Key AlphaFold Outputs:")
    print("  • Predicted structure (PDB file)")
    print("  • pLDDT confidence scores (per-residue)")
    print("  • PAE (Predicted Aligned Error) for multi-domain proteins")
    print("  • Multiple models ranked by confidence")
    print()
    print("Typical use cases:")
    print("  • Predicting structure of unknown proteins")
    print("  • Designing new proteins")
    print("  • Understanding protein-protein interactions")
    print("  • Drug discovery (finding binding sites)")
    print("  • Studying protein evolution")
    print("=" * 70)

def main():
    print("\n" + "=" * 70)
    print("         AlphaFold 'HELLO WORLD' Demonstration")
    print("=" * 70)
    print()
    print("This demonstrates the complete AlphaFold workflow:")
    print("  Sequence → Prediction → Analysis → Visualization")
    print()
    
    # Step 1: Sequence analysis
    analyze_sequence(VILLIN_SEQUENCE)
    
    # Step 2: Structure prediction (simulated)
    ca_coords, plddt_scores = simulate_alphafold_prediction(VILLIN_SEQUENCE)
    
    # Step 3: Structure analysis
    analyze_structure(ca_coords)
    
    # Step 4: Visualizations
    create_visualizations(ca_coords, plddt_scores, VILLIN_SEQUENCE)
    
    # Summary
    print_summary()

if __name__ == "__main__":
    main()
