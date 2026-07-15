#!/usr/bin/env python3
"""Render the PortBoard formula from a tagged GitHub release."""

from __future__ import annotations

import argparse
from pathlib import Path
import re


TAG_PATTERN = re.compile(r"^v\d+\.\d+\.\d+(?:(?:a|b|rc)\d+)?$")
SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")
TARGETS = (
    "darwin-arm64",
    "darwin-x64",
    "linux-arm64",
    "linux-x64",
)


def parse_checksums(text: str) -> dict[str, str]:
    checksums: dict[str, str] = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        checksum, filename = line.split(maxsplit=1)
        filename = filename.removeprefix("*")
        if not SHA256_PATTERN.fullmatch(checksum):
            raise ValueError(f"invalid SHA-256 for {filename}")
        checksums[filename] = checksum
    return checksums


def render_formula(tag: str, checksums: dict[str, str]) -> str:
    if not TAG_PATTERN.fullmatch(tag):
        raise ValueError(f"invalid PortBoard release tag: {tag}")

    archive_checksums: dict[str, str] = {}
    for target in TARGETS:
        filename = f"portboard-{target}.tar.gz"
        try:
            archive_checksums[target] = checksums[filename]
        except KeyError as error:
            raise ValueError(f"missing checksum for {filename}") from error

    version = tag.removeprefix("v")
    release_url = f"https://github.com/LeonPure/portboard/releases/download/{tag}"
    return f'''class Portboard < Formula
  desc "Discover and manage local development services from the terminal"
  homepage "https://github.com/LeonPure/portboard"
  version "{version}"
  license "MIT"

  on_macos do
    depends_on macos: :sequoia

    on_arm do
      url "{release_url}/portboard-darwin-arm64.tar.gz"
      sha256 "{archive_checksums['darwin-arm64']}"
    end

    on_intel do
      url "{release_url}/portboard-darwin-x64.tar.gz"
      sha256 "{archive_checksums['darwin-x64']}"
    end
  end

  on_linux do
    on_arm do
      url "{release_url}/portboard-linux-arm64.tar.gz"
      sha256 "{archive_checksums['linux-arm64']}"
    end

    on_intel do
      url "{release_url}/portboard-linux-x64.tar.gz"
      sha256 "{archive_checksums['linux-x64']}"
    end
  end

  def install
    binary = Dir["portboard-*"].fetch(0)
    bin.install binary => "portboard"
  end

  test do
    assert_match "portboard #{{version}}", shell_output("#{{bin}}/portboard --version")
  end
end
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", required=True)
    parser.add_argument("--checksums", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    checksums = parse_checksums(args.checksums.read_text(encoding="utf-8"))
    formula = render_formula(args.tag, checksums)
    args.output.write_text(formula, encoding="utf-8")


if __name__ == "__main__":
    main()
