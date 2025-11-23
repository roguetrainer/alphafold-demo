# Contributing to AlphaFold Examples

Thank you for your interest in contributing to AlphaFold Examples! This document provides guidelines and instructions for contributing.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Python version and OS
- Error messages/stack traces

### Suggesting Enhancements

Enhancement suggestions are welcome! Please include:
- Clear description of the feature
- Use case and motivation
- Possible implementation approach
- Example code if applicable

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/alphafold-examples.git
   cd alphafold-examples
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clear, commented code
   - Follow existing code style
   - Add tests if applicable
   - Update documentation

4. **Test your changes**
   ```bash
   python alphafold_hello_world_complete.py
   pytest tests/  # if tests exist
   ```

5. **Commit with clear messages**
   ```bash
   git add .
   git commit -m "Add feature: clear description of changes"
   ```

6. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

## 📋 Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions
- Comment complex logic
- Keep functions focused and modular

Example:
```python
def calculate_rmsd(coords1, coords2):
    """
    Calculate RMSD between two coordinate sets.
    
    Parameters:
        coords1 (np.ndarray): First coordinate set (N, 3)
        coords2 (np.ndarray): Second coordinate set (N, 3)
    
    Returns:
        float: RMSD in Angstroms
    """
    # Center both structures
    coords1_centered = coords1 - np.mean(coords1, axis=0)
    coords2_centered = coords2 - np.mean(coords2, axis=0)
    
    # Calculate RMSD
    diff = coords1_centered - coords2_centered
    rmsd = np.sqrt(np.mean(np.sum(diff**2, axis=1)))
    
    return rmsd
```

## 🧪 Testing

If adding new functionality:
- Include test cases
- Test with different Python versions (3.8, 3.9, 3.10, 3.11)
- Verify on different OS if possible (Linux, macOS, Windows)

## 📝 Documentation

When adding features:
- Update README.md
- Add docstrings
- Include usage examples
- Update ALPHAFOLD_GUIDE.md if relevant

## 🎯 Priority Areas

We especially welcome contributions in:

### High Priority
- Integration with real AlphaFold outputs
- AlphaFold-Multimer examples
- Performance optimizations
- Additional visualization methods
- Web interface for visualizations

### Medium Priority
- More example proteins
- PAE (Predicted Aligned Error) analysis
- Molecular dynamics integration
- Docker containerization
- CI/CD pipeline setup

### Good First Issues
- Documentation improvements
- Code comments
- Bug fixes
- Example additions
- Tutorial enhancements

## 🔍 Code Review Process

1. All PRs require review
2. Must pass automated checks (if configured)
3. Should include tests
4. Documentation must be updated
5. Changes should be backwards compatible

## 📜 Commit Message Guidelines

Use clear, descriptive commit messages:

```
Add: New feature or file
Fix: Bug fix
Update: Modification to existing feature
Docs: Documentation changes
Style: Code style changes (formatting, etc.)
Refactor: Code restructuring without behavior change
Test: Adding or updating tests
Chore: Maintenance tasks
```

Example:
```
Add: Binding pocket volume calculation

- Implement convex hull method for pocket volume
- Add visualization of pocket surface
- Include example in notebook
- Update documentation with usage
```

## 🐛 Bug Fix Process

1. Create issue describing bug
2. Reference issue in PR (`Fixes #123`)
3. Include test that reproduces bug
4. Fix the bug
5. Verify test passes

## ✅ Pull Request Checklist

Before submitting PR:

- [ ] Code follows project style
- [ ] All tests pass
- [ ] New tests added (if applicable)
- [ ] Documentation updated
- [ ] Comments added for complex logic
- [ ] Commit messages are clear
- [ ] Branch is up to date with main
- [ ] No unnecessary files included
- [ ] README.md updated if needed

## 🎓 Learning Resources

For contributors new to:

**AlphaFold**:
- [AlphaFold paper](https://www.nature.com/articles/s41586-021-03819-2)
- [ColabFold documentation](https://github.com/sokrypton/ColabFold)

**Structural Biology**:
- [Protein Data Bank](https://www.rcsb.org/)
- [Biopython tutorial](https://biopython.org/wiki/Documentation)

**Python Development**:
- [PEP 8 Style Guide](https://pep8.org/)
- [Real Python tutorials](https://realpython.com/)

## 📞 Getting Help

- Open an issue for questions
- Use GitHub Discussions for broader topics
- Tag maintainers for urgent issues

## 🙏 Recognition

Contributors will be:
- Listed in README.md
- Credited in release notes
- Acknowledged in relevant documentation

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🎉 Thank You!

Every contribution helps make this project better for the computational biology community!
