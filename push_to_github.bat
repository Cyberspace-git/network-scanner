@echo off
REM Script to push Network Scanner project to GitHub
REM Make sure you've created the repository at: https://github.com/new

echo ========================================
echo GitHub Repository Push Script
echo ========================================
echo.

REM Check if remote already exists
git remote get-url origin >nul 2>&1
if %errorlevel% == 0 (
    echo Remote 'origin' already exists.
    echo Current remote URL:
    git remote get-url origin
    echo.
    set /p continue="Continue with push? (y/n): "
    if /i not "%continue%"=="y" exit /b
) else (
    echo Adding remote repository...
    git remote add origin https://github.com/Cyberspace-git/network-scanner.git
    echo Remote added successfully.
    echo.
)

echo Renaming branch to 'main' (if needed)...
git branch -M main
echo.

echo Pushing code to GitHub...
git push -u origin main

if %errorlevel% == 0 (
    echo.
    echo ========================================
    echo SUCCESS! Code pushed to GitHub!
    echo Repository URL: https://github.com/Cyberspace-git/network-scanner
    echo ========================================
) else (
    echo.
    echo ========================================
    echo ERROR: Push failed!
    echo.
    echo Make sure:
    echo 1. The repository exists at: https://github.com/Cyberspace-git/network-scanner
    echo 2. You have write access to the repository
    echo 3. You're authenticated (may need: git config --global credential.helper wincred)
    echo ========================================
)

pause

