# GitHub Setup Instructions

Follow these commands to push your HMA Skill Lab to GitHub:

## Step 1: Navigate to Repository
```bash
cd /Users/arslan/Data/agentic_ai/hma-skill_lab
```

## Step 2: Check Git Status
```bash
git status
```

## Step 3: Stage All Files
```bash
git add .
```

## Step 4: Create Initial Commit
```bash
git commit -m "Initial commit: HMA Skill Lab with 17 Claude Code skills

- 6 Content Creation & Social Media skills
- 1 AWS Cloud Practitioner Prep skill
- 10 Development & Productivity skills
- Complete documentation and examples
- Educational-first approach for all content"
```

## Step 5: Add GitHub Remote
```bash
git remote add origin https://github.com/hfzarslan/hma-claide-skills.git
```

## Step 6: Push to GitHub
```bash
git push -u origin main
```

If you're on a different default branch (master instead of main), use:
```bash
git push -u origin master
```

---

## Alternative: Fresh Git Init (if needed)

If the git repository has issues from the rename, start fresh:

```bash
# Remove old git history (CAREFUL!)
rm -rf .git

# Initialize new repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: HMA Skill Lab with 17 Claude Code skills"

# Add remote
git remote add origin https://github.com/hfzarslan/hma-claide-skills.git

# Create main branch and push
git branch -M main
git push -u origin main
```

---

## Verify Files Being Pushed

Before pushing, verify what will be uploaded:

```bash
git status
```

**Should include:**
- `.claude/skills/` (all 17 skills)
- `.gitignore`
- `README.md`
- `hello-fastapi/`
- `fastapi.skill`

**Should NOT include (in .gitignore):**
- `aws_practitioner_prep/`
- `social_media_posts/`
- `tutorials/`
- `test_project/`

---

## After Pushing

Your repository will be live at:
https://github.com/hfzarslan/hma-claide-skills

Share it with:
```
# HMA Skill Lab
17 Claude Code skills for AI engineering, content creation, and productivity!
https://github.com/hfzarslan/hma-claide-skills
```
