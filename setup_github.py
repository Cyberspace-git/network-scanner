"""
Script to create GitHub repository and push code
Requires: pip install PyGithub
Usage: python setup_github.py
"""

import os
import subprocess
import sys

def create_github_repo():
    """Create GitHub repository using PyGithub library"""
    try:
        from github import Github
    except ImportError:
        print("Error: PyGithub library is required.")
        print("Please install it using: pip install PyGithub")
        print("\nAlternatively, you can create the repository manually:")
        print("1. Go to https://github.com/new")
        print("2. Repository name: network-scanner")
        print("3. Owner: Cyberspace-git")
        print("4. Create repository")
        print("5. Then run: git remote add origin https://github.com/Cyberspace-git/network-scanner.git")
        print("6. Then run: git push -u origin main")
        return False
    
    print("=" * 70)
    print("GitHub Repository Setup")
    print("=" * 70)
    print()
    
    # Get GitHub token
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        print("GitHub token not found in environment variable GITHUB_TOKEN")
        print()
        print("To create the repository, you need a GitHub Personal Access Token.")
        print("Steps to create a token:")
        print("1. Go to https://github.com/settings/tokens")
        print("2. Click 'Generate new token' -> 'Generate new token (classic)'")
        print("3. Give it a name (e.g., 'network-scanner-repo')")
        print("4. Select scope: 'repo' (full control of private repositories)")
        print("5. Generate token and copy it")
        print()
        token = input("Enter your GitHub Personal Access Token (or press Enter to skip): ").strip()
        if not token:
            print("\nSkipping automatic repository creation.")
            print_manual_instructions()
            return False
    
    try:
        # Initialize GitHub client
        g = Github(token)
        user = g.get_user("Cyberspace-git")
        
        # Check if repo already exists
        repo_name = "network-scanner"
        try:
            existing_repo = user.get_repo(repo_name)
            print(f"Repository '{repo_name}' already exists at: {existing_repo.html_url}")
            print("You can push to it directly using the git commands below.")
            return True
        except:
            pass
        
        # Create repository
        print(f"Creating repository '{repo_name}' under Cyberspace-git...")
        repo = user.create_repo(
            repo_name,
            description="Advanced network scanning tool using Nmap with NSE script support",
            private=False,
            has_issues=True,
            has_wiki=True,
            has_projects=True,
            auto_init=False
        )
        
        print(f"✓ Repository created successfully!")
        print(f"  URL: {repo.html_url}")
        print()
        
        # Set up remote and push
        print("Setting up git remote...")
        subprocess.run(["git", "remote", "add", "origin", repo.clone_url], check=False)
        
        # Check current branch
        result = subprocess.run(["git", "branch", "--show-current"], 
                              capture_output=True, text=True)
        current_branch = result.stdout.strip() or "main"
        
        print(f"Current branch: {current_branch}")
        print()
        print("To push your code, run:")
        print(f"  git push -u origin {current_branch}")
        print()
        print("Or if you want to push now, the script can do it for you.")
        push_now = input("Push code now? (y/n): ").strip().lower()
        
        if push_now == 'y':
            print("\nPushing code to GitHub...")
            result = subprocess.run(["git", "push", "-u", "origin", current_branch])
            if result.returncode == 0:
                print("✓ Code pushed successfully!")
            else:
                print("Error pushing code. You may need to push manually.")
        else:
            print("\nYou can push later using:")
            print(f"  git push -u origin {current_branch}")
        
        return True
        
    except Exception as e:
        print(f"Error creating repository: {e}")
        print_manual_instructions()
        return False


def print_manual_instructions():
    """Print manual instructions for creating GitHub repository"""
    print("\n" + "=" * 70)
    print("Manual GitHub Repository Setup Instructions")
    print("=" * 70)
    print()
    print("1. Go to https://github.com/new")
    print()
    print("2. Fill in the repository details:")
    print("   - Owner: Cyberspace-git")
    print("   - Repository name: network-scanner")
    print("   - Description: Advanced network scanning tool using Nmap with NSE script support")
    print("   - Visibility: Public (or Private if preferred)")
    print("   - DO NOT initialize with README, .gitignore, or license (we already have these)")
    print()
    print("3. Click 'Create repository'")
    print()
    print("4. Run these commands in the project directory:")
    print()
    print("   git remote add origin https://github.com/Cyberspace-git/network-scanner.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    print()
    print("=" * 70)


if __name__ == '__main__':
    # First, check if git repo is initialized and has commits
    result = subprocess.run(["git", "log", "--oneline", "-1"], 
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        print("Error: Git repository not initialized or no commits found.")
        print("Please run these commands first:")
        print("  git add .")
        print("  git commit -m 'Initial commit: Network Scanner Tool'")
        sys.exit(1)
    
    create_github_repo()

