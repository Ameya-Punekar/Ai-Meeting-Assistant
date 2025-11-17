# 🚀 GitHub Upload Checklist

**Complete this checklist before pushing to GitHub to ensure no sensitive information is exposed.**

---

## ✅ Pre-Upload Security Checklist

### 1. Sensitive Files

Check that these files are **NOT** in your repository:

```bash
# Run this command to check:
git status

# These should NOT appear:
- [ ] .env
- [ ] credentials.json
- [ ] token.json
- [ ] Any file with API keys
- [ ] Any file with email addresses
- [ ] Any personal meeting recordings
```

### 2. Verify .gitignore

```bash
# Check .gitignore contains:
- [ ] .env
- [ ] credentials.json  
- [ ] token.json
- [ ] __pycache__/
- [ ] *.pyc
```

### 3. Remove Personal Information

Search your code for any hardcoded personal info:

```bash
# Search for email addresses
grep -r "@gmail.com" --exclude-dir=.git .

# Search for API keys
grep -r "AIza" --exclude-dir=.git .

# Should only find them in:
# - .env.example (as placeholders)
# - Documentation (as examples)
```

### 4. Clean Git History

If you accidentally committed sensitive data:

```bash
# Remove .env from all commits (if you committed it)
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch .env" \
  --prune-empty --tag-name-filter cat -- --all

# Force push (⚠️ WARNING: This rewrites history!)
git push origin --force --all
```

### 5. Check Example Files

Verify example files have no real data:

- [ ] `.env.example` has placeholder values
- [ ] `credentials.json.example` has placeholder values
- [ ] Documentation uses "your-email@gmail.com" not real emails

---

## 📋 Upload Steps

### 1. Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `meeting-minutes-ai`
3. Description: "AI-powered meeting transcription and documentation system"
4. Visibility: **Public** or **Private**
5. **Do NOT** initialize with README (we have our own)
6. Click "Create repository"

### 2. Replace README

```bash
# Backup current README
mv README.md README_LOCAL.md

# Use GitHub-ready README
mv README_GITHUB.md README.md
```

### 3. Update README with your GitHub username

```bash
# Edit README.md and replace:
# YOUR_USERNAME → your-actual-github-username
```

### 4. Create LICENSE

Choose a license:
- **MIT** - Most permissive (recommended)
- **GPL** - Copyleft
- **Apache 2.0** - Patent protection

See [choosealicense.com](https://choosealicense.com/)

### 5. Initial Commit

```bash
# Initialize git (if not already)
git init

# Add all files
git add .

# Check what will be committed
git status

# Verify no sensitive files are staged
# Should NOT see: .env, credentials.json, token.json

# Commit
git commit -m "Initial commit: Meeting Minutes AI v1.0"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/meeting-minutes-ai.git

# Push
git branch -M main
git push -u origin main
```

---

## 🔍 Post-Upload Verification

### 1. Check GitHub Repository

Visit your repository and verify:

- [ ] README displays correctly
- [ ] No .env file visible
- [ ] No credentials.json visible
- [ ] No token.json visible
- [ ] Documentation links work
- [ ] Images/badges display

### 2. Clone and Test

```bash
# In a different folder:
cd /tmp
git clone https://github.com/YOUR_USERNAME/meeting-minutes-ai.git
cd meeting-minutes-ai

# Verify .env is NOT present
ls -la | grep .env
# Should only see: .env.example

# Verify credentials.json is NOT present
find . -name "credentials.json" -type f
# Should only see: credentials.json.example
```

### 3. Test Setup Guide

Follow your own SETUP_GUIDE.md as a new user would:

- [ ] Can you install dependencies?
- [ ] Are instructions clear?
- [ ] Any missing steps?

---

## 📝 Optional Enhancements

### Add Topics (GitHub Tags)

In GitHub repository settings, add topics:
- `ai`
- `machine-learning`
- `streamlit`
- `meeting-automation`
- `transcription`
- `crewai`
- `python`

### Add Badges

Already in README_GITHUB.md:
- Python version
- Streamlit version
- License

### Create GitHub Pages

For documentation hosting:

1. Go to Settings → Pages
2. Source: `main` branch
3. Folder: `/docs` or root
4. Save

### Add GitHub Actions

For CI/CD (future):

```yaml
# .github/workflows/test.yml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.10
      - run: pip install -r requirements.txt
      - run: python -m pytest tests/
```

---

## 🚨 Emergency: Accidentally Exposed Secrets

If you accidentally pushed sensitive data:

### 1. Immediately Revoke Credentials

- **Gemini API Key:** Delete and create new at https://aistudio.google.com/app/apikey
- **Gmail OAuth:** Revoke at https://myaccount.google.com/permissions
- **Recreate credentials.json**

### 2. Remove from Git History

```bash
# Install BFG Repo Cleaner
# https://rtyley.github.io/bfg-repo-cleaner/

# Remove file from all commits
bfg --delete-files .env
bfg --delete-files credentials.json

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive

# Force push
git push origin --force --all
```

### 3. Check if Data was Accessed

- Check GitHub repository insights → Traffic
- Review any notifications from Google
- Monitor for unusual activity

---

## ✅ Final Checklist

Before making repository public:

- [ ] All sensitive files removed
- [ ] .gitignore properly configured
- [ ] README has no personal info
- [ ] Example files have placeholders only
- [ ] Documentation reviewed
- [ ] Repository cloned and tested
- [ ] LICENSE added
- [ ] .env.example provided
- [ ] SETUP_GUIDE complete
- [ ] No API keys in code
- [ ] No emails in code
- [ ] Git history clean

---

## 🎉 You're Ready!

Your repository is now safe to make public!

**Remember:**
- Never commit .env or credentials
- Regularly review what you're pushing
- Keep backups of your credentials separately
- Update dependencies regularly

**Good luck with your GitHub repository! 🚀**
