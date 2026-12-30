#!/bin/bash
# Install the programs of the test sessions in the guest, as the user driver. No login exists at this moment.
set -euo pipefail
CLAUDE=2.1.358 GROK=1.0.112 NODE=v26.15.1
work=$(mktemp -d)
cd "$work"
sudo mkdir -p /etc/postgresql-common
echo 'create_main_cluster = false' | sudo tee /etc/postgresql-common/createcluster.conf > /dev/null
sudo apt-get update -q > /dev/null
sudo DEBIAN_FRONTEND=noninteractive apt-get install -qy postgresql gnupg jq lsof libatomic1 > /dev/null

curl -fsSLO "https://nodejs.org/dist/$NODE/node-$NODE-linux-arm64.tar.xz"
curl -fsSL "https://nodejs.org/dist/$NODE/SHASUMS256.txt" | grep " node-$NODE-linux-arm64.tar.xz$" | sha256sum -c -
sudo tar -xJf "node-$NODE-linux-arm64.tar.xz" -C /usr/local --strip-components=1 --no-same-owner --exclude='*.md' --exclude=LICENSE

curl -fsSL https://claude.ai/install.sh | bash -s "$CLAUDE" > /dev/null
release="https://downloads.claude.ai/claude-code-releases/$CLAUDE"
curl -fsSL https://downloads.claude.ai/keys/claude-code.asc | gpg --quiet --import
curl -fsSLO "$release/manifest.json"
curl -fsSLO "$release/manifest.json.sig"
gpg --status-fd 1 --verify manifest.json.sig manifest.json 2> /dev/null | grep -q 'VALIDSIG 31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE'
echo "$(jq -r '.platforms["linux-arm64"].checksum' manifest.json)  $HOME/.local/share/claude/versions/$CLAUDE" | sha256sum -c -
sudo install -m 755 -o root -g root "$HOME/.local/share/claude/versions/$CLAUDE" /usr/local/bin/claude

curl -fsSL https://x.ai/cli/install.sh | bash -s "$GROK" > /dev/null
sudo install -m 755 -o root -g root "$(readlink -f "$HOME/.grok/bin/grok")" /usr/local/bin/grok
sha256sum /usr/local/bin/grok

export npm_config_cache="$work/npm" PLAYWRIGHT_BROWSERS_PATH="$work/browsers"
npx -y playwright@1.66.1 install --with-deps chromium > /dev/null
npx -y -p @playwright/mcp@0.0.88 playwright-mcp install-browser chromium > /dev/null
for package in playwright@1.66.1 @playwright/test@1.66.1 playwright @playwright/test "pg@8 typescript@5 @types/node@26 @types/pg@8" "pg typescript @types/node @types/pg" oxlint@1.100.0 oxlint; do
  mkdir "p$RANDOM$RANDOM" && (cd "$(ls -td p*/ | head -1)" && npm init -y > /dev/null && npm install --no-audit --no-fund $package > /dev/null)
done
sudo rm -rf /opt/jardin/npm-cache /opt/jardin/browsers
sudo cp -R "$work/npm" /opt/jardin/npm-cache
sudo cp -R "$work/browsers" /opt/jardin/browsers
sudo chown -R root:root /opt/jardin
sudo chmod -R u+rwX,go+rX,go-w /opt/jardin
cd / && rm -rf "$work"
claude --version; grok --version; node --version; psql --version
