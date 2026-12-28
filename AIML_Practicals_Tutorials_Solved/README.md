# AIML Practicals & Tutorials – Solved

This repository contains worked solutions for all **30 practical experiments** and **15 tutorial tasks** listed in the supplied `AIML_Practicals_Tutorials_UnitWise.xlsx`.

## Repository structure
- `practicals/` – 30 individually runnable Python programs.
- `tutorials/` – unit-wise written answers for all 15 tutorial tasks.

## Run the practicals
1. Install Python 3.10 or newer.
2. Clone/download this repository.
3. Open a terminal in the repository folder.
4. Run any practical, for example:
   ```bash
   python practicals/07_breadth_first_search.py
   ```
5. Practical 28 creates three PNG chart files and needs Matplotlib:
   ```bash
   pip install matplotlib
   python practicals/28_data_visualization.py
   ```

All other practicals use the Python standard library.

## Important notes about the source workbook
- The workbook lists Prolog for Experiments 1–18 (with some entries marked Prolog/Python), and Python for Experiments 19–30. The practical programs here are Python versions so they can be run consistently with one installed language. If your instructor strictly requires Visual Prolog source, these Python versions should be treated as algorithmic reference implementations, not as Visual Prolog submissions.
- The workbook has mismatches between the **Task / Title** and **Experiment Description** for Experiments 10–13. To make the discrepancy visible rather than silently choosing one, the code follows the task/title: Exp 10 Blocks World, Exp 11 Water Jug, Exp 12 Tic-Tac-Toe, Exp 13 disease diagnosis. Check with your instructor which description is intended.
- Exp 15 is labelled “Resolution Problems (Theory)” and is represented by a small unification/resolution demonstration.
- The medical examples (Exp 13 and 29) are educational demonstrations only, not diagnosis or medical advice. The legal and loan examples are simplified classroom rules, not real eligibility/credit decisions.
- The synthetic values in Exp 20, 22, 23 and 26 are illustrative, not trained or validated predictive models.

## Suggested GitHub upload
Create a new GitHub repository, then upload the contents of this folder (not the ZIP file alone), or push with Git:
```bash
git init
git add .
git commit -m "Add solved AIML practicals and tutorials"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
