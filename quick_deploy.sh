#!/bin/bash

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}   🚀 AI Requirement Test Generator - Deploy${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Get GitHub token
echo -e "${YELLOW}Enter your GitHub Personal Access Token:${NC}"
echo -e "(Create one at: https://github.com/settings/tokens)"
read -s GITHUB_TOKEN
echo ""

# Variables
GITHUB_USERNAME="Haider094"
REPO_NAME="ai-requirement-test-generator"

echo -e "${BLUE}[1/5]${NC} Creating repository on GitHub..."
curl -s -H "Authorization: token $GITHUB_TOKEN" \
     -H "Accept: application/vnd.github.v3+json" \
     https://api.github.com/user/repos \
     -d "{\"name\":\"$REPO_NAME\",\"description\":\"AI-powered tool that automatically generates test cases from software requirements\",\"private\":false}" > /dev/null 2>&1

echo -e "${BLUE}[2/5]${NC} Initializing git repository..."
git init > /dev/null 2>&1
git branch -m main > /dev/null 2>&1

echo -e "${BLUE}[3/5]${NC} Configuring git..."
git config user.email "wajahat.haider2399@gmail.com"
git config user.name "Wajahat Haider"

echo -e "${BLUE}[4/5]${NC} Creating commit..."
git add .
git commit -m "Initial commit: AI-powered Requirements-to-Test-Case Generator

Features:
- FastAPI REST API for test case generation
- LLM-powered analysis of software requirements
- Automatic generation of functional, negative, and boundary tests
- Traceability matrix for requirement coverage
- Docker support for containerized deployment" > /dev/null 2>&1

echo -e "${BLUE}[5/5]${NC} Pushing to GitHub..."
git remote remove origin 2>/dev/null
git remote add origin "https://${GITHUB_TOKEN}@github.com/${GITHUB_USERNAME}/${REPO_NAME}.git"
git push -u origin main 2>&1

if [ $? -eq 0 ]; then
    # Clear token from remote URL for security
    git remote set-url origin "https://github.com/${GITHUB_USERNAME}/${REPO_NAME}.git"
    
    echo ""
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN}   ✅ SUCCESS! Project deployed to GitHub${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo -e "🔗 Your repository: ${BLUE}https://github.com/${GITHUB_USERNAME}/${REPO_NAME}${NC}"
    echo ""
    echo -e "${YELLOW}Next steps:${NC}"
    echo "1. Go to your GitHub profile"
    echo "2. Click 'Customize your pins'"
    echo "3. Pin this repository"
    echo ""
else
    echo ""
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${RED}   ❌ Deployment failed${NC}"
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "Check that:"
    echo "1. Your token has 'repo' permissions"
    echo "2. You're connected to the internet"
    echo "3. The repository name isn't already taken"
fi
