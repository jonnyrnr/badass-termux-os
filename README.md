<div align="center">
<img src="docs/banner.svg" alt="Badass Termux OS" width="100%">

<a href="https://jonnyrnr.github.io/badass-termux-os/"><img alt="demo live" src="https://img.shields.io/badge/demo-live-ff3b5c?style=for-the-badge&logo=githubpages&logoColor=fff"></a>
<a href="https://github.com/jonnyrnr/badass-termux-os/actions"><img alt="deploy" src="https://img.shields.io/github/actions/workflow/status/jonnyrnr/badass-termux-os/pages.yml?style=for-the-badge&label=build"></a>
<a href="LICENSE"><img alt="license MIT" src="https://img.shields.io/badge/license-MIT-22c55e?style=for-the-badge"></a>

<img alt="Termux" src="https://img.shields.io/badge/Termux-3DDC84?style=flat-square&logo=android&logoColor=000">
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=fff">
<img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=fff">
<img alt="Bash" src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=fff">
<img alt="Android" src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=000">

### Turn an Android phone into a portable network/security lab with a desktop.

**[▶ Open the live app](https://jonnyrnr.github.io/badass-termux-os/)** · project page

</div>

<p align="center"><img src="docs/screenshot.png" alt="Badass Termux OS screenshot" width="820"></p>

> ⚠️ For use only on networks and devices you own or are explicitly authorised to test.

## ✨ Features

- **Omni-Hub** (Streamlit): whois, nmap, nikto, John the Ripper, searchsploit, aircrack-ng in one tabbed dashboard
- **Safe execution**: tools run via `subprocess` with argument lists (no shell), timeouts, friendly "not installed" messages
- **Nexus GUIs** (CustomTkinter): subnet discovery, port refresh, serial hardware hub for ESP32/Arduino
- **Watchdog**: `maintain_hub.sh` restarts the hub if it dies
- **Desktop dotfiles**: XFCE4, Thunar, GTK and `termux.properties` for Termux:X11
- **One-line installer** for Termux

## 🧠 How it works

```mermaid
flowchart LR
  T[Termux] --> H[badass_hub.py<br/>Streamlit :8501]
  H -- subprocess, no shell --> K[nmap · nikto · john · searchsploit · aircrack-ng<br/>proot-distro]
  T --> X[Termux:X11 + XFCE<br/>dotfiles/]
  X --> N[nexus_*.py<br/>CustomTkinter GUIs]
  N -- pyserial --> E[ESP32 / Arduino]
  W[maintain_hub.sh] -. restarts .-> H
```

| Path | What it is |
|---|---|
| `badass_hub.py` | Streamlit dashboard |
| `nexus_ultra.py` (+ `nexus_final/launch/minimal.py`) | desktop GUIs; `nexus_ultra.py` is the most complete |
| `maintain_hub.sh` | watchdog for the hub |
| `dotfiles/` | XFCE4 / GTK / Termux config |
| `install.sh` | one-line installer |

## 🚀 Run it

In Termux:
```bash
curl -fsSL https://raw.githubusercontent.com/jonnyrnr/badass-termux-os/main/install.sh | bash
cd ~/badass-termux-os && streamlit run badass_hub.py     # http://localhost:8501
```
| Port | Service |
|---|---|
| 8501 | Streamlit hub |
| 8080 | code-server (VS Code) |
| 8022 | sshd (PC ↔ phone bridge) |

## 🗺️ Roadmap

- [ ] Merge the four `nexus_*.py` variants into one app
- [ ] Scan history and report export from the hub
- [ ] proot-distro bootstrap for the Kali tools

## 📄 License

MIT © Jonathan Wiese ([@jonnyrnr](https://github.com/jonnyrnr)). See [LICENSE](LICENSE).
