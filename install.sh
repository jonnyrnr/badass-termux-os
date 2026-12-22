#!/data/data/com.termux/files/usr/bin/bash
# Badass Termux OS installer: clones the repo and installs the hub's dependencies.
# Usage (in Termux):  curl -fsSL https://raw.githubusercontent.com/jonnyrnr/badass-termux-os/main/install.sh | bash
set -e
echo "[*] Updating packages"
pkg update -y
pkg install -y git python x11-repo termux-api
pkg install -y termux-x11-nightly || echo "[!] termux-x11-nightly not available; desktop GUIs will be skipped"
DEST="$HOME/badass-termux-os"
if [ -d "$DEST/.git" ]; then git -C "$DEST" pull --ff-only; else git clone https://github.com/jonnyrnr/badass-termux-os.git "$DEST"; fi
cd "$DEST"
echo "[*] Installing Python requirements"
pip install -r requirements.txt
echo
echo "[ok] Installed to $DEST"
echo "    Start the hub:   cd $DEST && streamlit run badass_hub.py   (http://localhost:8501)"
echo "    Keep it alive:   bash maintain_hub.sh &"
echo "    Tools (nmap, nikto, john, exploitdb, aircrack-ng) are installed separately, e.g. in proot-distro."
