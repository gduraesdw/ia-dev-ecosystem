Corporate / Regulated version

This folder documents additional controls for regulated environments.

Recommended configuration changes:

- Enforce `.github/workflows/checklist-corp.yml` in protected branches.
- Require `compliance-approved` label to be applied by a compliance reviewer before merge.
- Add additional automated scanners (SCA, secret scanning) as required by policy.
