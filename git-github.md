# Git and GitHub

This lesson follows the Git and GitHub slides. Git runs on your computer and
tracks snapshots of a project. GitHub hosts online repositories so you can
share and collaborate on code.

## Key ideas

- A **commit** is a saved snapshot of your changes.
- A **branch** is an independent line of work. A branch per feature helps keep
  changes organized.
- A **pull request** asks to merge a branch and gives the team a place to
  review it.
- GitHub also provides issues and project boards for tracking work.

## A basic feature workflow

Run these commands from a terminal. Replace the example URL and branch name
with values for your project.

```bash
git clone <repository-url>
cd <repository-folder>
git switch -c my-feature

# Edit and test your files.
git add .
git commit -m "Add my feature"
git push -u origin my-feature
```

Then open a pull request on GitHub when the branch is ready for review. To
update your local copy with changes from the current remote branch, use:

```bash
git pull
```

## Good repository habits

- Make small commits with clear messages.
- Test your changes before pushing.
- Ask for review before merging a pull request.
- Never commit passwords, API keys, or other secrets.
- Add generated or local-only files to `.gitignore`, for example:

```gitignore
.env
node_modules/
dist/
```

The `.env` example is a reminder to keep local secrets out of Git; ignoring the
file does not replace safe secret storage. Do not put real credentials in
lesson files or commits.
