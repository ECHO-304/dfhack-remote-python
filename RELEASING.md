# Release checklist

## One-time setup

1. Create GitHub environments named `testpypi` and `pypi`. Restrict deployment
   to version tags. Add a required reviewer for production if available.
2. Configure [PyPI](https://pypi.org/manage/account/publishing/) and
   [TestPyPI](https://test.pypi.org/manage/account/publishing/) separately for
   Trusted Publishing. Use project `dfhack-remote`, the actual GitHub owner and
   repository, workflow filename `publish.yml`, and the corresponding environment.
   A new project needs a pending publisher. No upload token is stored in GitHub.
3. For the first release, replace the pre-release install note in `README.md` with
   `python -m pip install dfhack-remote` and `uv add dfhack-remote` before building.

## Each release

1. Update the version, changelog and compatibility notes. Run the README commands,
   check generated changes, and confirm the supported game versions with live tests.
2. After CI passes on main, tag the reviewed commit as `v<version>` and push that tag.
3. Run **Publish** manually on that tag to upload to TestPyPI. A branch selection
   skips publication. Inspect both artifacts and test the wheel in a clean environment.
4. Publish a GitHub Release for the same tag to upload to production PyPI.
   This also applies to published prereleases. Select a prerelease version in the
   package metadata if appropriate. Never move a released tag or reuse a version.

Both routes run the full test matrix, check that the tag matches the package
version, and publish only the artifacts built in that run. The publishing job
has OIDC permission and does not check out or execute the project.
