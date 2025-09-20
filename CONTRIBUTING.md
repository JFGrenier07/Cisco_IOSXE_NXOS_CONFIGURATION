# Contributing to Universal Network Configuration Applier

Thank you for your interest in contributing to this project! We welcome contributions from the community.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear description of the problem
- Steps to reproduce the issue
- Expected vs actual behavior
- Your environment details (Python version, OS, target device type)
- Log output if applicable

### Suggesting Features

For feature requests, please create an issue with:
- A clear description of the proposed feature
- Use case and benefits
- Any relevant examples or mockups

### Code Contributions

1. **Fork the Repository**
   ```bash
   git clone https://github.com/JFGrenier07/Universal_Network_Configurator.git
   cd Universal_Network_Configurator
   ```

2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Your Changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test Your Changes**
   - Test with different device types if possible
   - Ensure no regression in existing functionality
   - Test error handling scenarios

5. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "Add feature: your feature description"
   ```

6. **Push and Create Pull Request**
   ```bash
   git push origin feature/your-feature-name
   ```
   Then create a pull request on GitHub.

## Development Guidelines

### Code Style

- Use Python 3.6+ compatible syntax
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings for functions and classes
- Keep functions focused and concise

### Documentation

- Update README.md for significant changes
- Add examples for new features
- Update CHANGELOG.md for releases
- Include inline comments for complex logic

### Testing

While we don't have automated tests yet, please manually test:
- Connection to different device types
- Error handling scenarios
- Large configuration files
- Various command types

## Platform Support

When adding support for new platforms:

1. **Create Example Configuration**
   - Add example config file in `examples/` directory
   - Use representative commands for that platform
   - Include comments explaining platform-specific syntax

2. **Update Documentation**
   - Add platform to supported list in README
   - Include any platform-specific notes
   - Add example usage in documentation

3. **Test Thoroughly**
   - Test with actual devices when possible
   - Test error scenarios
   - Verify prompt detection works correctly

## Code Review Process

1. All contributions require review
2. Maintainers will review for:
   - Code quality and style
   - Functionality and correctness
   - Documentation completeness
   - Backward compatibility

## Community Guidelines

- Be respectful and inclusive
- Help others learn and grow
- Focus on constructive feedback
- Share knowledge and experiences

## Questions?

If you have questions about contributing:
- Create an issue for discussion
- Check existing issues for similar questions
- Contact the maintainer: [@JFGrenier07](https://github.com/JFGrenier07)

Thank you for contributing! 🚀