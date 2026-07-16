class Portboard < Formula
  desc "Discover and manage local development services from the terminal"
  homepage "https://github.com/LeonPure/portboard"
  version "0.1.0a3"
  license "MIT"

  on_macos do
    depends_on macos: :sequoia

    on_arm do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a3/portboard-darwin-arm64.tar.gz"
      sha256 "4e795e60fb9941bfeb8e31203f6857a6d3c6528c164e04dab7891d65d46bf5d5"
    end

    on_intel do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a3/portboard-darwin-x64.tar.gz"
      sha256 "d2580b7da58d770fef2124fed9637f3f99868d27b0c39d646cda51c3fd1e1142"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a3/portboard-linux-arm64.tar.gz"
      sha256 "3e3fa3507a27c63ab4fdd12e20688b3eb396f4f499fc1ae0fb0e5720c1142995"
    end

    on_intel do
      url "https://github.com/LeonPure/portboard/releases/download/v0.1.0a3/portboard-linux-x64.tar.gz"
      sha256 "9d2f9f87653cbf4277312cdfa0aeadaedaedb9881c64cf9170b355dfe5a80e12"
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
