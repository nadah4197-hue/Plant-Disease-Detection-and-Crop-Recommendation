# Plant Disease Detection & Crop Recommendation

Agricultural AI graduation-project prototype combining deep learning for crop-specific disease classification and machine learning for crop selection.

## Features and implementation

| Component | Implementation |
|---|---|
| Plant disease classification | Flask, OpenCV, Keras; corn, cotton, grape, potato, tomato |
| Crop recommendation | Random Forest inference; 7 soil/weather features and 22 crop labels |
| SmartCrop | Separate Streamlit prototype; StandardScaler + Gaussian Naive Bayes training |
| Account records | Flask-Login, SQLAlchemy, original SQL Server database configuration |

The Flask inference code resizes images to 224 × 224 and scales pixel values by 255. VGG19 is indicated by the corn, cotton and potato model filenames; Inception by the tomato filename. Grape architecture and model metadata are unverified.

## Structure

- `plant_disease_detection/`: Flask app, HTML templates, all original CSS/JS, disease and supplement tables.
- `crop_recommendation/`: Streamlit application, training scripts, tabular crop dataset.
- `training/`: historical CNN training script.
- `docs/`: architecture, artifact inventory, setup, security review and credits.
- `scripts/restore_artifacts.py`: local restoration utility for original binary assets and model files.

## Setup and project status

See [restore instructions](docs/RESTORE_ARTIFACTS.md), [local setup](docs/LOCAL_SETUP.md), [artifact inventory](docs/ARTIFACTS.md), and [architecture](docs/ARCHITECTURE.md). The restoration manifest lists 77 binary/static assets and 9 trained model files with their original paths and byte sizes. They remain on authorized Drive storage rather than in Git. Download only the listed files, then run the restoration utility. Image training datasets and virtual environments remain outside Git. The Flask source was adjusted to read configuration from environment variables and hash passwords; remaining security and runtime issues are documented. No end-to-end run or measured model accuracy has been independently verified.

## Attribution and responsible use

See [credits](docs/CREDITS.md) and [security review](docs/SECURITY.md). This graduation-project collection incorporates third-party work; retain original attributions and verify licenses before public redistribution. Educational use only; model predictions require field validation and are not a substitute for agronomic advice.
