# BhuMe Boundary Correction Take-Home

## Overview

This submission implements a simple boundary correction approach using the example truth plots provided in each village bundle.

The objective is to improve parcel boundary locations relative to the official cadastral data while providing a confidence score for each correction.

## Approach

### 1. Load Village Data

The solution loads:

* input.geojson
* imagery.tif
* example_truths.geojson

for each village.

### 2. Estimate Village-Wide Shift

For plots that appear in the example truth dataset, the centroid difference between the official boundary and the truth boundary is calculated.

The median X and Y shift values are then computed.

### 3. Correct Plot Boundaries

The median shift is applied to all parcel geometries in the village.

This produces a corrected boundary prediction for every plot.

### 4. Confidence Estimation

Confidence values are assigned using normalized parcel area.

Larger parcels generally receive slightly higher confidence because their geometry is less sensitive to small positional errors.

### 5. Output

Predictions are exported in the required GeoJSON contract format containing:

* plot_number
* status
* confidence
* method_note
* geometry

## Results

### Vadnerbhairav

* Median IoU: 0.713
* Improvement over official boundaries: +0.112
* Calibration: 0.829

### Malatavadi

* Median IoU: 0.588
* Improvement over official boundaries: +0.090
* Calibration AUC: 1.000

## Limitations

This approach assumes that most boundary error can be approximated by a village-level translation.

It does not currently model local distortions, rotations, or image-derived boundary alignment.

## Future Improvements

* Localized correction models
* Boundary alignment using imagery
* Confidence estimation based on image features
* Automatic flagging of uncertain parcels
