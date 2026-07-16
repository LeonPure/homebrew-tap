# Homebrew Tap

Official Homebrew formulae for projects published by LeonPure.

## PortBoard

Install the current PortBoard release:

```bash
brew install LeonPure/tap/portboard
```

Upgrade an existing installation:

```bash
brew upgrade portboard
```

PortBoard supports arm64 and x86_64 on macOS 15 or newer and Linux systems
compatible with Ubuntu 22.04. The formula downloads native executables from
the matching GitHub Release and verifies their SHA-256 checksums.

Formula updates are prepared on dedicated branches. The release workflow opens
a pull request as `github-actions[bot]`. The owner approves its workflow run,
waits for the full four-platform CI suite, and reviews the pull request before
the protected `main` branch can be updated.
