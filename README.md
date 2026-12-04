# NEXUS LOADER

Windows desktop launcher prototype with:
- FiveM Full: detects common FiveM install locations; otherwise asks the user to select `FiveM.exe` and remembers it for that Windows account.
- ROB RUN: launches Steam App ID `4262460` using the Steam protocol.
- Update check: checks GitHub Releases on startup and offers an explicit **Update Now** confirmation.

## Run from source
1. Install Python 3.10+ on Windows.
2. Run `python launcher.py`.

## Build a Windows EXE
On Windows, double-click `build.bat`. It installs PyInstaller and creates `dist\NexusLoader.exe`.

## Configure the updater
1. Create a public GitHub repository for the launcher.
2. In `launcher.py`, replace `YOUR_GITHUB_USERNAME` and `NEXUS-LOADER` with your GitHub owner and repository name.
3. Publish releases with version tags such as `v1.0.1`.
4. Attach an installer named exactly `NexusLoader-Setup.exe` to each release.
5. The app checks the latest release and asks the user before downloading and running that installer.

The updater does not silently install anything. The user must confirm the update.

## Notes
- FiveM cannot be bundled with this launcher. Each user must install FiveM and GTA V legitimately.
- ROB RUN must be owned/installed through Steam. Steam must be installed and signed in.
- "READY" means the launcher entry is available; it does not guarantee that the game is installed.
- This is a starter project, not a signed production installer. A Windows build and real GitHub release repository are required before distributing it.


## Build without installing Python on your PC (GitHub Actions)
1. Create a GitHub account and a new repository named `NEXUS-LOADER`.
2. Upload the contents of this folder to the repository (including the hidden `.github` folder).
3. Open the repository's **Actions** tab.
4. Open **Build NEXUS LOADER**, then the latest successful run.
5. Under **Artifacts**, download `NexusLoader-Windows`.
6. Extract it; `NexusLoader.exe` is inside.

GitHub builds the Windows EXE on its own Windows runner. No Python installation is needed on your computer.
