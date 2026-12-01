# GitHub Actions CI/CD for AWS Lambda
Python Lambda with a CI/CD pipeline built in GitHub Actions.

**On every pull request:** 

pytest -> ruff linting -> Bandit static analysis (SAST) -> pip-audit dependency scanning (SCA) -> gitleaks secret scanning.
Branch protection requires all checks to pass before merging to main.

**Next:** OIDC-authenticated deploy to AWS Lambda with an approval gate,
smoke tests, and alias-based rollback.
