#!/bin/bash

# Configuration - CHANGE THESE VALUES
GITHUB_USERNAME="Haider094"
REPO_NAME="ai-requirement-test-generator"
PROJECT_DIR="ai-requirement-test-generator"

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  GitHub Project Deployment Script${NC}"
echo -e "${BLUE}========================================${NC}"

# Step 1: Check if git is installed
if ! command -v git &> /dev/null; then
    echo -e "${RED}Error: Git is not installed. Please install git first.${NC}"
    exit 1
fi

# Step 2: Navigate to project directory
if [ ! -d "$PROJECT_DIR" ]; then
    echo -e "${RED}Error: Project directory '$PROJECT_DIR' not found.${NC}"
    echo "Make sure you've unzipped the project first."
    exit 1
fi

cd "$PROJECT_DIR"
echo -e "${GREEN}✓ Entered project directory${NC}"

# Step 3: Initialize git repository
if [ ! -d ".git" ]; then
    git init
    echo -e "${GREEN}✓ Initialized git repository${NC}"
else
    echo -e "${BLUE}→ Git repository already initialized${NC}"
fi

# Step 4: Add all files
git add .
echo -e "${GREEN}✓ Added all files to staging${NC}"

# Step 5: Create initial commit
git commit -m "Initial commit: AI-powered Requirements-to-Test-Case Generator

Features:
- FastAPI REST API for test case generation
- LLM-powered analysis of software requirements
- Automatic generation of functional, negative, and boundary tests
- Traceability matrix for requirement coverage
- Multiple output formats (JSON, Markdown)
- Docker support for containerized deployment"

echo -e "${GREEN}✓ Created initial commit${NC}"

# Step 6: Rename branch to main (if needed)
git branch -M main
echo -e "${GREEN}✓ Set branch to 'main'${NC}"

# Step 7: Add remote origin
REMOTE_URL="https://github.com/${GITHUB_USERNAME}/${REPO_NAME}.git"
git remote remove origin 2>/dev/null  # Remove if exists
git remote add origin "$REMOTE_URL"
echo -e "${GREEN}✓ Added remote origin: $REMOTE_URL${NC}"

# Step 8: Push to GitHub
echo ""
echo -e "${BLUE}Pushing to GitHub...${NC}"
echo -e "${BLUE}(You may be prompted for your GitHub credentials)${NC}"
echo ""

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}========================================${NC}"
    echo -e "${GREEN}  ✓ Successfully deployed to GitHub!${NC}"
    echo -e "${GREEN}========================================${NC}"
    echo ""
    echo -e "Your project is now live at:"
    echo -e "${BLUE}https://github.com/${GITHUB_USERNAME}/${REPO_NAME}${NC}"
    echo ""
    echo -e "Next steps:"
    echo -e "1. Go to your GitHub profile"
    echo -e "2. Click 'Customize your pins'"
    echo -e "3. Pin this repository"
else
    echo ""
    echo -e "${RED}========================================${NC}"
    echo -e "${RED}  Error: Failed to push to GitHub${NC}"
    echo -e "${RED}========================================${NC}"
    echo ""
    echo "Common issues:"
    echo "1. Repository doesn't exist - Create it first at:"
    echo "   https://github.com/new"
    echo ""
    echo "2. Authentication failed - Set up a Personal Access Token:"
    echo "   https://github.com/settings/tokens"
    echo ""
    echo "3. Try pushing manually:"
    echo "   git push -u origin main"
fi
