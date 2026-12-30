# snyk-to-md releases

`snyk-to-md` converts Snyk CLI JSON (`snyk test --json` and `snyk code test --json`) into Markdown reports for GitHub Actions Step Summaries.

This repository contains the setup action and the releases. The source repository is private.

## GitHub Actions

```yaml
- uses: snyk-ps/snyk-to-md-releases@v0.1.0-prerelease

- name: Snyk test and summary
  env:
    SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
  run: |
    code=0
    snyk test --json > snyk.json || code=$?
    snyk-to-md snyk.json
    exit "$code"
```

The Snyk CLI must already be installed in the job. The last line keeps the Snyk result, so the step still fails when Snyk finds issues.

The action supports Linux and macOS runners. It installs its own Python 3.12 and does not change the version your workflow uses.

### Versions

- **Prereleases:** pin the full tag, for example `@v0.1.0-prerelease`.
- **Stable releases:** pin the full tag, or use the major tag (for example `@v1`) to receive updates. Major tags exist only after the first stable release of that version.
- **Branches:** `@main` does not work, because only release tags contain the command.

## Single-file download

Requires Python 3.12 or newer.

```bash
base=https://github.com/snyk-ps/snyk-to-md-releases/releases/download/v0.1.0-prerelease
curl -fsSLO "$base/snyk-to-md"
curl -fsSLO "$base/snyk-to-md.sha256"
sha256sum -c snyk-to-md.sha256   # macOS: shasum -a 256 -c snyk-to-md.sha256
chmod +x snyk-to-md

snyk test --json | ./snyk-to-md
```

While this repository is internal, download with an authenticated GitHub CLI instead:

```bash
gh release download v0.1.0-prerelease --repo snyk-ps/snyk-to-md-releases
```

## Container image

```bash
docker run --rm -i ghcr.io/snyk-ps/snyk-to-md:v0.1.0-prerelease < snyk.json
```

While the image is private, run `docker login ghcr.io` first.
