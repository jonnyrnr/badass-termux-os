# Badass Termux OS — Android Pentest Command Center

Turns an Android phone (Termux) into a portable network/security lab with a desktop: a **Streamlit "Omni-Hub"** dashboard that wraps common Kali tools, several **CustomTkinter "Nexus"** GUIs for network discovery and ESP32/Arduino serial hardware, and dotfiles for an XFCE desktop over Termux:X11.

> For use only on networks and devices you own or are authorised to test.

<!-- Screenshot: add a capture of the running app at docs/screenshot.png and uncomment the line below -->
<!-- ![Screenshot](docs/screenshot.png) -->

## What's inside

| Path | What it is |
|---|---|
| `badass_hub.py` | Streamlit dashboard: whois, nmap, nikto, John the Ripper, searchsploit, aircrack-ng (tools run without a shell; missing tools show a friendly message) |
| `nexus_final.py`, `nexus_launch.py`, `nexus_minimal.py`, `nexus_ultra.py` | CustomTkinter desktop GUIs: subnet discovery, port refresh, serial "hardware hub" for ESP32/Arduino (iterations of the same idea; `nexus_ultra.py` is the most complete) |
| `maintain_hub.sh` | watchdog that restarts the Streamlit hub if it stops |
| `dotfiles/` | XFCE4, Thunar, GTK and `termux.properties` config for the Termux:X11 desktop |

## Getting started (Termux)

```bash
pkg install python nodejs termux-api x11-repo -y
pkg install termux-x11-nightly -y            # for the desktop GUIs
pip install -r requirements.txt
streamlit run badass_hub.py                   # http://localhost:8501
```

The Kali tools themselves (nmap, nikto, john, exploitdb, aircrack-ng) are installed separately, e.g. inside a `proot-distro` Kali/Debian container.

| Port | Service |
|---|---|
| 8080 | code-server (VS Code) |
| 8501 | Streamlit hub |
| 8022 | sshd (PC ↔ phone bridge) |

## Tech stack

Python 3 · Streamlit · CustomTkinter · pyserial · Termux / Termux:X11 · XFCE

## Status

Scripts compile (`python -m py_compile`). Cleaned in this pass: the repo previously contained a full copy of the Termux home folder, including a **private ADB key**, shell history, PulseAudio cookie, ~87 MB of pip cache and third-party binaries; these were removed and are now ignored. Fixed a shell-injection risk (`os.system` with the interface name).

**Next steps:** merge the four `nexus_*.py` variants into one app, add an install script, and screenshots.

## License

MIT — see [LICENSE](LICENSE).
