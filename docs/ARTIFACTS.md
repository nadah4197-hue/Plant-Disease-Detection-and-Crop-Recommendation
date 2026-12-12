# Model and dataset inventory

Large artifacts are intentionally not checked into Git. Obtain the original files from the project owner or their authorized source. The Drive location is not published here because its access and redistribution permissions have not been verified.

## Flask application artifacts

Place these files alongside `plant_disease_detection/app.py` in the original application layout:

| Filename | Approximate size |
| --- | ---: |
| AG_Corn_Plant_VGG19 .h5 | 81.4 MB |
| AG_COTTON_plant_VGG19.h5 | 81.4 MB |
| AI_Grape.h5 | 6.9 MB |
| AI_Potato_VGG19.h5 | 81.1 MB |
| AI_Tomato_model_inception.h5 | 94.2 MB |
| Crop_Recomandation_RF.pkl | 3.55 MB |
| disease_info.csv | 46.7 KB |
| supplement_info.csv | 13.3 KB |

Additional saved classifiers supplied: `Crop_Recomandation_SVC.pkl`, `Crop_Recomandation.pkl`.

The separate SmartCrop application expects `model.pkl` and its training code expects `SmartCrop-Dataset.csv`.

Only deserialize trusted pickle files. The original training and serialization library versions must be checked for compatibility.

## Dataset sources listed in the supplied documentation

- [Tomato leaf dataset](https://www.kaggle.com/kaustubhb999/tomatoleaf)
- [Corn or maize leaf disease dataset](https://www.kaggle.com/smaranjitghose/corn-or-maize-leaf-disease-dataset)
- [Cotton disease dataset](https://www.kaggle.com/janmejaybhoi/cotton-disease-dataset)
- [PlantVillage grape dataset](https://www.kaggle.com/piyushmishra1999/plantvillage-grape)
- [Potato leaf disease dataset](https://www.kaggle.com/muhammadardiputra/potato-leaf-disease-dataset)
- [Crop recommendation dataset](https://www.kaggle.com/atharvaingle/crop-recommendation-dataset)

These are source links from the original documentation, not an independently verified match to every supplied file. Check each dataset's license before redistributing images or CSV data.

## Dataset folder inventory

Corn: Blight, Common_Rust, Gray_Leaf_Spot, Healthy. Grape: Black rot, Esca, leaf blight, healthy. Cotton and potato: train/validation/test directories. Tomato: train/validation directories. Image counts and class-index mappings have not been independently verified.
