#!/bin/bash
# Git setup script for Universal Network Configuration Applier

echo "Setting up Git repository for Universal Network Configuration Applier..."

# Initialize git repository if not already done
if [ ! -d ".git" ]; then
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already exists"
fi

# Add all files
git add .

# Initial commit
git status
echo ""
echo "Ready to commit all files. Creating initial commit..."
git commit -m "Initial release v1.0.0

✨ Features:
- Universal network device configuration applier
- Support for Cisco IOS, IOS XE, NX-OS, Nokia SROS
- Raw CLI output display
- Error detection with continuation prompts
- Example configurations for multiple platforms
- Comprehensive documentation

🚀 Ready for GitHub deployment"

echo ""
echo "✅ Repository prepared for GitHub!"
echo ""
echo "Next steps:"
echo "1. Create repository on GitHub: https://github.com/JFGrenier07/Universal_Network_Configurator"
echo "2. Add remote: git remote add origin https://github.com/JFGrenier07/Universal_Network_Configurator.git"
echo "3. Push to GitHub: git push -u origin main"
echo ""
echo "🎉 Project is ready for deployment!"