# Plant Disease Detection & Crop Recommendation

Agricultural AI graduation-project prototype combining image classification and soil/climate-based crop recommendation.

## Overview

- Flask-based plant disease detection for corn, cotton, grape, potato and tomato.
- Keras models: VGG19 indicated by the corn, cotton and potato filenames; Inception indicated by the tomato filename. Grape architecture is not yet verified.
- Random Forest inference for 22 crop labels using nitrogen, phosphorus, potassium, temperature, humidity, pH and rainfall.
- Separate SmartCrop Streamlit prototype with a StandardScaler/Gaussian Naive Bayes training pipeline and evaluation utilities.
- Original Flask account/subscription records use SQLAlchemy and SQL Server.

## Repository status

This is a staged portfolio repository. Original data and trained weights remain on Drive; see `docs/ARTIFACTS.md` when available. Source, dependencies and third-party credits are being reviewed. Model accuracy, end-to-end execution and deployment have not been independently verified. No performance claims are made.

## Responsible use

Educational prototype only; predictions require field validation and do not replace agronomic or laboratory advice. Original third-party attributions and dataset licensing must be preserved. This repository does not assert ownership of external models, datasets or templates.
