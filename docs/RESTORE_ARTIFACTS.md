# Restore model weights and UI assets

The Python applications, all twelve HTML templates, all original CSS/JS files and three CSV tables are checked in. Original binary UI assets and trained weights remain on authorized Google Drive storage; they have not been committed.

1. Download the `Planet Disease Model` and `SmartCrop-master` folders from the [original AI Model folder](https://drive.google.com/drive/folders/1rmmvMDoFEI8e01wraowA5yZXHClK1_sT). You may download only the individual model files and static assets listed in [artifact-manifest.json](artifact-manifest.json), rather than downloading image training datasets or virtual environments. Extract the folders under a local directory called `AI Model` (preserve the original names).
2. From the root of this Git repository, run:

   ```bash
   python scripts/restore_artifacts.py --source "C:/path/to/AI Model"
   python scripts/restore_artifacts.py --check
   ```

   Use `--group static` or `--group model` to restore only one group. The script checks recorded file sizes, copies original files, leaves mismatched existing files untouched, and creates an empty local upload directory. It does not change Google Drive permissions, download automatically, execute pickles or copy historical user uploads. Size checks are not cryptographic integrity or model validation.

3. Continue with [LOCAL_SETUP.md](LOCAL_SETUP.md). Model artifacts and runtime compatibility remain unverified. For the SmartCrop Flask API in `crop_recommendation/main.py`, install the additional Flask and Flask-CORS packages in its compatible environment if using that API.

Training datasets remain on Drive or their original dataset sources. Do not publish without confirming licenses and completing security and runtime testing.
