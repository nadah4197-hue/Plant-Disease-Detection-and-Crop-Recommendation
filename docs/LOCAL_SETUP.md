# Local setup (not yet runtime tested)

This private repository contains the transferred Python applications, HTML templates, tabular datasets, and recovered top-level styles/scripts. The original source is retained on [Google Drive](https://drive.google.com/drive/folders/1rmmvMDoFEI8e01wraowA5yZXHClK1_sT) subject to its existing access permissions.

1. Download model files and the remaining static assets from [Planet Disease Model](https://drive.google.com/drive/folders/1IklOjJBPBz-d6IeesI_B4uzvw_e4lNcL). Merge the original `static` directory into `plant_disease_detection/static`, preserving paths; exclude previously uploaded user images if present. Do not copy the original virtual environment or overwrite the reviewed Python code.
2. Place the five H5 models and RF pickle in `plant_disease_detection/` under their exact original names (see [ARTIFACTS.md](ARTIFACTS.md)).
3. Create an isolated compatible Python environment; install `plant_disease_detection/requirements.txt`. The original environment was named myenv38; exact version compatibility is unverified. Configure `DATABASE_URL` and a freshly generated `FLASK_SECRET_KEY` as environment variables, provision the database and plans, and run `python app.py` from that directory. Existing passwords must be migrated/reset, and the upload directory must exist. Use local testing only.
4. For the separate SmartCrop app, obtain its trusted `model.pkl` from [SmartCrop-master](https://drive.google.com/drive/folders/1qrX2vk_Qusl-Qi3wrUYm9ttM7LNke_-v) or retrain using its original training script after checking dependency compatibility. Run `streamlit run app.py` from `crop_recommendation/`.

The large image training datasets remain in the original Drive folders. No Drive sharing settings have been changed. See [SECURITY.md](SECURITY.md) for remaining limitations. Do not publish the private repository until provenance, licensing, security and model performance have been reviewed.
