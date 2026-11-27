# SHA-256 Hash Verification Report

**Case ID:** CASE-OMEGA-001  
**Evidence ID:** E-01  
**Evidence file:** Case_Omega_Server_Synthetic.img  
**File size:** 65536 bytes (64 KiB)  
**Acquisition type:** Synthetic virtual evidence artifact  
**Date prepared:** 27 November 2026  

## Hash values

- **SHA-256:** `c3451b9d6fe8e684cec1afb6de213423ba983d27cca3b39f37a0afb983e30fe8`
- **MD5 (supplementary):** `7a2774c91faeefeee24a642afa8a4c7b`

## Verification procedure

1. A synthetic evidence image was generated for this academic simulation.
2. SHA-256 was calculated over the complete image file.
3. The file was read again and SHA-256 was recalculated.
4. The two SHA-256 values were compared.

**Initial SHA-256:** `c3451b9d6fe8e684cec1afb6de213423ba983d27cca3b39f37a0afb983e30fe8`  
**Verification SHA-256:** `c3451b9d6fe8e684cec1afb6de213423ba983d27cca3b39f37a0afb983e30fe8`  
**Result:** MATCH – the file remained unchanged between the two calculations.

## Interpretation

A matching SHA-256 value indicates that the file's contents were unchanged between the two hash calculations. It does not prove that the artifact came from a real hospital server or that a physical acquisition occurred.

## Limitation

This is not a physical disk acquisition and was not created using FTK Imager or `dd`. It is a generated synthetic binary artifact containing fictional investigation data, prepared to demonstrate evidence hashing and integrity verification.
