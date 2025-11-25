# Contributing to Markdown Converter

Thank you for your interest in contributing to Markdown Converter! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for all contributors.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected vs. actual behaviour
- Your environment (OS, Python version, etc.)
- Any relevant error messages or screenshots

### Suggesting Enhancements

We welcome suggestions for new features or improvements:
- Open an issue with the "enhancement" label
- Describe the feature and its use case
- Explain why it would be useful to other users

### Pull Requests

1. **Fork the repository** and create a new branch from `main`
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation if needed
   - Test your changes thoroughly

3. **Test your changes**
   ```bash
   # Install dependencies
   pip install -r requirements.txt
   
   # Test the application
   streamlit run app.py
   ```

4. **Commit your changes**
   - Write clear, descriptive commit messages
   - Reference any related issues

5. **Push and create a Pull Request**
   - Push your branch to your fork
   - Create a PR with a clear description
   - Reference any related issues

## Development Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd MarkDown-Converter
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   streamlit run app.py
   ```

## Code Style Guidelines

- Follow PEP 8 Python style guide
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and modular
- Comment complex logic

## Adding New Converters

To add a new conversion format:

1. Create a new folder: `MD-to-FORMAT/`
2. Add `__init__.py` and `converter.py`
3. Implement `convert_md_to_format()` function
4. Update `app.py` to include the new converter
5. Update `requirements.txt` if new dependencies are needed
6. Update `README.md` with the new format

Example converter structure:
```python
def convert_md_to_format(md_file_path: str, output_path: str = None) -> str:
    """
    Convert a Markdown file to FORMAT.
    
    Args:
        md_file_path: Path to the input Markdown file
        output_path: Path for the output file (optional)
    
    Returns:
        Path to the created file
    """
    # Implementation here
    return output_path
```

## Testing

Before submitting a PR, please:
- Test all affected converters
- Verify the UI works correctly
- Check for any linting errors
- Ensure no files are accidentally saved to disk

## Documentation

- Update `README.md` if adding new features
- Add docstrings to new functions
- Update this file if contributing guidelines change

## Questions?

If you have questions about contributing, feel free to:
- Open an issue with your question
- Check existing issues and discussions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing to Markdown Converter! 🎉

