# GitHub Actions CI/CD for AWS Lambda
Python Lambda with a CI/CD pipeline built in GitHub Actions.

## Pipeline

**On every pull request:** pytest, ruff linting, Bandit static analysis (SAST),
and pip-audit dependency scanning (SCA), with gitleaks secret scanning in a
parallel job. Branch protection requires all checks to pass before merging.

**On merge to main:**
1. Deploy waits for approval in the `production` environment.
2. GitHub authenticates to AWS with OIDC (no stored keys) and assumes a
   least-privilege IAM role scoped to a single function.
3. The pipeline records the version currently behind the `live` alias,
   uploads the new code, publishes a new Lambda version, and points `live` at it.
4. A smoke test invokes `live` and requires a 200 response.
5. If any step fails, `live` is automatically pointed back to the previous version.

## Lessons learned
- My first OIDC deploy failed with `AssumeRoleWithWebIdentity` denied. I decoded
  the token claims and found GitHub's `sub` includes immutable owner/repo IDs
  (`repo:Legit0r@44990920/...`), so I updated the trust policy to match.
- pytest couldn't import `app` until I set `pythonpath = .` in `pytest.ini`.
- To prove rollback works, I forced the smoke test to fail after a deploy: the
  pipeline published version 3, the check failed, and `live` rolled back to version 2.

## Next
- Define the infrastructure (Lambda, alias, IAM role, OIDC provider) in Terraform
- CloudWatch error alarms with SNS notifications
