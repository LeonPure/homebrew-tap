class Portboard < Formula
  desc "Discover and manage local development services from the terminal"
  homepage "https://github.com/LeonPure/portboard"
  version "0.1.0a2"
  license "MIT"

  on_macos do
    depends_on macos: :sequoia

    on_arm do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a2/portboard-darwin-arm64.tar.gz"
      sha256 "ad30fb1a4a191b21925642bed46b863f164c5f3e9d3b950a3d4022960d35f621"
    end

    on_intel do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a2/portboard-darwin-x64.tar.gz"
      sha256 "2dfddbd8c9379e166277ed7d4cce78969ec3f075ddb9862b1285fd3dc0485e35"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a2/portboard-linux-arm64.tar.gz"
      sha256 "eb17252bddce88a3802ba9a7277f1bbc05134258d546e4f6664de264c8161dee"
    end

    on_intel do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a2/portboard-linux-x64.tar.gz"
      sha256 "401d734ecc9048186aee137cf2a93473aca68cfc25e930a489681b3689e686c8"
    end
  end

  def install
    binary = Dir["portboard-*"].fetch(0)
    bin.install binary => "portboard"
  end

  test do
    assert_match "portboard #{version}", shell_output("#{bin}/portboard --version")
  end
end
