# Architecture

## Plant disease detection (original Flask prototype)

```mermaid
flowchart LR
  A[Leaf image and selected crop] --> B[Flask]
  B --> C[OpenCV resize 224 x 224 and scale]
  C --> D[Crop-specific Keras classifier]
  D --> E[Argmax and class mapping]
  E --> F[HTML prediction result]
```

The original preprocessing uses OpenCV's default image channel order; its match to the training pipeline requires validation. The code handles corn, cotton, grape, potato, and tomato. Actual model metadata and accuracy have not been verified.

## Crop recommendation

```mermaid
flowchart LR
  A[Seven soil and climate features] --> B[Random Forest inference]
  B --> C[22 crop label mapping]
  D[SmartCrop CSV] --> E[80/20 train test split]
  E --> F[StandardScaler and GaussianNB]
  F --> G[Accuracy and confusion matrix]
```

The separate SmartCrop training script defines candidate classifiers, preprocessing pipelines and ten-fold cross-validation utilities, while its executed training pipeline fits Gaussian Naive Bayes. No evaluation result has been independently reproduced.
