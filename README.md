# Agnes video generation

This repository contains a GitHub Actions workflow that runs the Agnes video service on a hosted GitHub runner and uploads the generated MP4 as a downloadable workflow artifact.

## One-time setup

1. Create a **new** Agnes API key. Do not reuse a key previously pasted into a chat or document.
2. In this repository, open **Settings → Secrets and variables → Actions → New repository secret**.
3. Set the secret name to `AGNES_API_KEY` and paste the new key as its value. Never commit the key to a file.
4. Open the **Actions** tab and select **Generate Agnes video**.
5. Choose **Run workflow**, enter a scene prompt, and select an Agnes clip duration (8, 10, or 12 seconds).
6. When the run succeeds, open the run and download the artifact named `agnes-video-<run number>`. It contains the original clip and a 15-second review copy (the final 3 seconds are held on the last frame).

## Important limitations

- GitHub Actions runs on a temporary hosted Linux machine; it does not use your Windows laptop.
- The Agnes free upstream service can be busy or rate-limited. A failed run does not necessarily mean the workflow code is broken.
- The first run installs the Agnes service and may take several minutes.
- The workflow does not publish the video anywhere. It only stores it as a GitHub Actions artifact for seven days.
- The workflow has not yet been run end-to-end. A successful commit proves the workflow file was added, not that Agnes generated a video.
