# Publish PyQuest

## 1. Create your repository
Create a new public GitHub repository named `pyquest` when you are ready to share the project. Review the source and remove any private material before publishing.

From the extracted project folder:
```bash
git init -b main
git add .
git commit -m "Build PyQuest educational Python adventure"
git remote add origin https://github.com/YOUR_USERNAME/pyquest.git
git push -u origin main
```

Replace YOUR_USERNAME with your real GitHub username.

## 2. Enable GitHub Pages
In repository Settings → Pages, choose GitHub Actions as the source. The included workflow installs dependencies, runs tests, builds the Pygbag web app and deploys the resulting artifact. Trigger it from Actions if the initial push happened before Pages was enabled.

The default project URL is https://YOUR_USERNAME.github.io/pyquest/ (replace YOUR_USERNAME). Confirm the actual URL in the Pages settings or successful deployment before adding it to your résumé.

## 3. Check the deployed game
Open the URL in a desktop browser, wait for Pygbag to load Python, and click the canvas. Test all five missions and at least one incorrect response. Test typing mode and both hints. Guided choices are suited to pointer input; small screens and mobile virtual keyboards may require device-specific testing. A first load needs internet access to retrieve runtime files.

If the workflow fails, inspect the build log. You can alternatively build locally using `python -m pygbag --build game`, serve the generated web directory, and publish its contents using a dedicated Pages branch with a .nojekyll file. Do not commit generated builds unless using that alternative approach.

## 4. Résumé entry
After deploying and personally reviewing the game:

**PyQuest | Python, Pygame, AST, Pytest**
- Developed a five-mission educational Python game for young beginners, introducing print, variables, conditionals, loops and debugging through interactive challenges.
- Implemented guided and text-based learning modes, progressive hints, visual feedback and a restricted Python interpreter with automated tests.

Add the repository link and verified live demo URL.
