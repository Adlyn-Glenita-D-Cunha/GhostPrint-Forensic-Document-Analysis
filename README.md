\# GhostPrint — Forensic Document Analysis



GhostPrint is an AI-assisted forensic document analysis platform based on Variational Autoencoders (VAEs).



\## Project Overview



The project compares a Vanilla VAE with the proposed GhostPrint-VAE for reconstruction-based anomaly analysis of digital documents.



The system:



\- accepts a document image as input

\- preprocesses the image to 256 × 256 RGB

\- reconstructs the document using the selected VAE

\- calculates reconstruction residuals

\- calculates an anomaly score

\- provides an AI-assisted forensic indication

\- displays comparative analytics from Phase 3



\## Models



\### Vanilla VAE



A standard Variational Autoencoder used as the baseline model.



\### GhostPrint-VAE



The proposed VAE incorporates pixel, structural, and edge-aware reconstruction objectives.



\## Phase 4



The Phase 4 application provides:



1\. Home / Project Overview

2\. Forensic Analysis

3\. Analytics \& Comparison



\## Technology



\- Python

\- PyTorch

\- Streamlit

\- NumPy

\- Pillow

\- Pandas



\## Important Note



The system provides an AI-assisted forensic indication based on reconstruction anomalies. It should not be interpreted as definitive proof of document forgery.



\## Running Locally



```bash

pip install -r requirements.txt

streamlit run app.py

