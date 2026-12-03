# GitHub Actions CI/CD for AWS Lambda
Python Lambda with a CI/CD pipeline built in GitHub Actions.

**On every pull request:** pytest, ruff linting, Bandit static analysis (SAST),
and pip-audit dependency scanning (SCA), with gitleaks secret scanning in a
parallel job. Branch protection requires all checks to pass before merging.

**On merge to main:** approval-gated deploy to the `production` environment,
authenticated to AWS with OIDC (no stored keys) using a least-privilege IAM
role scoped to a single function, followed by a post-deploy smoke test.

**Next:** Lambda versions + alias for automatic rollback, infrastructure in
AWS CDK, and CloudWatch error alarms.

## Lessons learned
- My first OIDC deploy failed with `AssumeRoleWithWebIdentity` denied. I decoded
  the token claims and found GitHub's `sub` includes immutable owner/repo IDs
  (`repo:Legit0r@44990920/...`), so I updated the trust policy to match.
- pytest couldn't import `app` until I set `pythonpath = .` in `pytest.ini`.
