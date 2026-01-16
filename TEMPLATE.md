Checklist Action Template

How to use this template:

- The project includes a checklist configuration at `.github/checklist.yaml`.
- When opening a PR include the checklist section (see `.github/PULL_REQUEST_TEMPLATE.md`).
- The workflow `.github/workflows/checklist.yml` will validate that required items are checked in the PR body.
- For corporate/regulatory usage, use the workflow `.github/workflows/checklist-corp.yml` which requires the `compliance-approved` label on the PR.

Customize `.github/checklist.yaml` to add or remove items.
