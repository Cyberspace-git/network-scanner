#!/bin/bash
# Script to push Network Scanner project to GitHub
# Make sure you've created the repository at: https://github.com/new

echo "========================================"
echo "GitHub Repository Push Script"
echo "========================================"
echo ""

# Check if remote already exists
if git remote get-url origin >/dev/null 2>&1; then
    echo "Remote 'origin' already exists."
    echo "Current remote URL:"
    git remote get-url origin
    echo ""
    read -p "Continue with push? (y/n): " continue
    if [[ ! "$continue" =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "Adding remote repository..."
    git remote add origin https://github.com/Cyberspace-git/network-scanner.git
    echo "Remote added successfully."
    echo ""
fi

echo "Renaming branch to 'main' (if needed)..."
git branch -M main
echo ""

echo "Pushing code to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "========================================"
    echo "SUCCESS! Code pushed to GitHub!"
    echo "Repository URL: https://github.com/Cyberspace-git/network-scanner"
    echo "========================================"
else
    echo ""
    echo "========================================"
    echo "ERROR: Push failed!"
    echo ""
    echo "Make sure:"
    echo "1. The repository exists at: https://github.com/Cyberspace-git/network-scanner"
    echo "2. You have write access to the repository"
    echo "3. You're authenticated (may need: git config --global credential.helper store)"
    echo "========================================"
    exit 1
fi

