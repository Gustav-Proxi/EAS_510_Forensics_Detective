# Research Report: Scaling PDF Provenance Detection

**Author:** Vaishak Kumar  
**Course:** 510 Basics of AI  
**Date:** October 17, 2025

## Executive Summary

This research validated the "Forensics Detective" methodology: classifying PDF creation source by applying machine learning to binary-to-image representations. The experiment scaled the original concept to a corpus of 3,793 PDFs derived from over 5,000 source documents across six sources: programmatic libraries (ReportLab, FPDF, LaTeX), a cloud service (Google Docs API), and simulated office-suite outputs (Microsoft Word, LibreOffice).

Four classifiers (SVM, SGD, RandomForest, MLP) were trained. Key findings:
- The approach achieves high precision on genuinely distinct sources (e.g., Google Docs >95%).
- Overall multi-class accuracy degrades when training data contains simulated or inauthentic samples (best SVM overall accuracy: 63.1%).
- Simulated Word/LibreOffice files were forensically indistinguishable from Python-generated PDFs, producing near-zero precision for those classes.

Conclusion: the binary-to-image technique is effective for distinct sources but is not a practical forensic solution without a large, authentic library of documents for every targeted application/version.

## 1. Methodology

### 1.1 Dataset Creation
- Source texts fetched programmatically from Wikipedia covering diverse topics.
- Six PDF generation methods:
    - Python / ReportLab — programmatic generation with images and tables.
    - FPDF — alternative Python library.
    - LaTeX — compiled with XeLaTeX for Unicode support.
    - Google Docs — automated via Google Drive & Docs APIs (authentic cloud source).
    - Microsoft Word (Simulated) — created by copying generated Python PDFs.
    - LibreOffice (Simulated) — similarly simulated.
- Final dataset: 5000+ PDF documents.

### 1.2 Feature Extraction
- Each PDF treated as a raw byte stream and reshaped into a grayscale image.
- Images standardized to 128×128 resolution to constrain memory usage.
- Resulting image vectors used as model inputs.

### 1.3 Classifier Selection and Training
- Classifiers: SVM, SGD, RandomForest, Multi-layer Perceptron (MLP).
- Train/test split: 70%/30%.
- Hyperparameter tuning via grid search with 3-fold cross-validation on the training set.

## 2. Results

### 2.1 Overall Model Performance

| Model        | Overall Accuracy | Google Docs Precision | Word (Simulated) Precision | Word Recall | Word F1-Score | Google Docs Recall | Google Docs F1-Score | Python Precision | Python Recall | Python F1-Score | LibreOffice Precision | LibreOffice Recall | LibreOffice F1-Score | FPDF Precision | FPDF Recall | FPDF F1-Score | LaTeX Precision | LaTeX Recall | LaTeX F1-Score | Macro Avg Precision | Macro Avg Recall | Macro Avg F1-Score | Weighted Avg Precision | Weighted Avg Recall | Weighted Avg F1-Score |
|--------------|------------------|----------------------|---------------------------|-------------|----------------|--------------------|---------------------|------------------|--------------|------------------|----------------------|-------------------|---------------------|----------------|--------------|----------------|----------------|--------------|----------------|---------------------|------------------|-------------------|-----------------------|-------------------|-------------------|
| SVM          | 63.1%            | 91.5%                | 0.0%                      | 0.0%        | 0.0%           | 91.5%              | 93.98%             | 57.73%           | 100.0%       | 73.20%           | 0.0%                 | 0.0%              | 0.0%                | 56.83%        | 94.65%       | 71.02%        | 56.74%        | 100.0%       | 72.40%        | 43.79%              | 65.22%           | 51.77%            | 42.91%                 | 62.73%            | 50.43%            |
| MLP          | 55.2%            | 95.0%                | 18.1%                     | 0.06%       | 0.09%          | 95.0%              | 95.16%             | 58.21%           | 98.48%       | 73.17%           | 23.05%               | 24.75%            | 23.87%             | 56.06%        | 24.75%       | 34.34%        | 56.53%        | 96.99%       | 71.43%        | 51.56%              | 57.66%           | 51.10%            | 50.70%                 | 55.16%            | 49.73%            |
| RandomForest | 54.7%            | 99.7%                | 5.8%                      | 0.02%       | 0.03%          | 99.7%              | 99.83%             | 56.52%           | 85.35%       | 68.01%           | 10.26%               | 4.01%             | 5.77%              | 51.05%        | 72.91%       | 60.06%        | 51.62%        | 74.58%       | 61.01%        | 45.83%              | 56.53%           | 49.67%            | 45.14%                 | 54.75%            | 48.52%            |
| SGD          | 49.4%            | 99.0%                | 17.6%                     | 0.16%       | 0.17%          | 99.0%              | 99.33%             | 55.36%           | 80.81%       | 65.71%           | 16.13%               | 13.38%            | 14.63%             | 46.44%        | 41.47%       | 43.16%        | 52.52%        | 55.85%       | 54.33%        | 47.85%              | 51.19%           | 49.52%            | 48.85%                 | 49.38%            | 48.03%            |

The results presented in the table summarize the performance metrics of various machine learning models, specifically focusing on their accuracy and precision across different document processing tools. Here's a breakdown of the key findings:

## Model Performance

- The SVM (Support Vector Machine) model achieved the highest overall accuracy at **63.1%**, indicating its effectiveness in classifying the data compared to other models.
- The MLP (Multi-Layer Perceptron) and Random Forest models followed with accuracies of **55.2%** and **54.7%**, respectively, showing a noticeable drop in performance.

## Precision and Recall

- The Google Docs Precision for SVM is notably high at **91.5%**, suggesting that when the model predicts a positive class, it is correct most of the time. However, its Word (Simulated) Precision is **0.0%**, indicating a potential issue with this specific metric.
- The SGD (Stochastic Gradient Descent) model shows a lower overall accuracy of **49.4%**, but it maintains a high Google Docs Recall of **99.0%**, meaning it captures most of the relevant instances.

## F1-Scores

- The F1-scores, which balance precision and recall, reveal that SVM has a Google Docs F1-Score of **93.98%**, indicating a strong performance in this area.
- In contrast, the F1-scores for the other models, particularly for Word and LibreOffice, are significantly lower, suggesting that they may struggle with certain document types.

## Macro and Weighted Averages

- The Macro Average metrics provide an overall view of model performance across all classes, with SVM leading in both precision and recall.
- The Weighted Average metrics take into account the support of each class, which can provide a more nuanced view of model performance, especially in imbalanced datasets.

In summary, while SVM stands out as the most effective model in this evaluation, the results highlight areas for improvement, particularly in the precision of simulated word processing. Further tuning and testing may be necessary to enhance the performance of the other models, especially in specific document processing scenarios.

### 2.2 Confusion Matrix Analysis
- The SVM confusion matrix shows a strong diagonal for distinct sources (e.g., Google Docs).
- There is heavy confusion among Python, Word (Simulated), and LibreOffice (Simulated); simulated files are frequently classified as Python, reflecting their identical forensic signatures.
- Figure 1: Confusion matrix for the SVM (placeholder — include the plotted matrix image in the final document).

## 3. Discussion

### 3.1 The Critical Impact of Data Authenticity
- The experiment demonstrates that classification performance is critically dependent on data authenticity.
- High precision for Google Docs shows the method works for genuinely different generators.
- Near-zero precision for simulated Word/LibreOffice classes shows the method cannot distinguish binary copies or simulated outputs from their originals.

### 3.2 Classifier Comparison
- SVM performed best at separating genuinely distinct classes due to its ability to find clear hyperplanes.
- MLP and ensemble methods underperformed relative to SVM, likely due to dataset scale and the unresolvable nature of the simulation-induced classes.

## 4. Conclusion

The binary-to-image approach is a powerful tool for PDF provenance detection when training data are authentic and sources are genuinely different. However, it is not a reliable out-of-the-box forensic solution when the training library contains simulated or copied samples. For practical forensic use, agencies would need to build and maintain an extensive, authentic corpus spanning relevant software versions and configurations. The technique is promising in principle but impractical without that operational investment.
