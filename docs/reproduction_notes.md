# Reproduction Notes

This document explains what can and cannot be reproduced from this repository.

The repository supports inspection of the panel-detection method and reproduction of the numerical evaluation reported in the accompanying paper. It does **not** provide a fully self-contained reproduction package, because the copyrighted comic-book page images used in the study are not redistributed.

## 1. What is included

This repository includes:
<!--  
Add CITATION.cff below when ready.
-->
```text
detect_panels.py
evaluate_panels.py
cvat2csv.xsl
requirements.txt
LICENSE
CITATION.cff
data/corpus_manifest.csv
data/gold_annotations.csv
data/predictions.csv
data/per_page_results.csv
docs/annotation_guidelines.md
docs/data_format.md
docs/reproduction_notes.md
docs/copyright_note.md
results/metrics_summary.csv
```


## 2. What is not included

This repository does **not** include:

```text
copyrighted comic-book page images
image overlays derived from copyrighted pages
full comic-book scans
cropped page images
panel crops
```

The absence of page images is intentional. The evaluated comics pages remain copyrighted and must be obtained independently by readers who wish to rerun the detector on the original image set.

## 3. Levels of reproducibility

Because the original page images are not included, there are two different levels of reproducibility.

### 3.1 Reproducing the numerical evaluation

Readers can reproduce the reported numerical evaluation from the included CSV files.

This does **not** require access to the copyrighted page images.

The relevant files are:

```text
data/gold_annotations.csv
data/predictions.csv
data/per_page_results.csv
```

The gold-standard annotation file contains the manually annotated panel boxes. The prediction file contains the detector’s predicted panel boxes. The per-page results file records the page-level evaluation counts.

### 3.2 Rerunning the detector

Readers can rerun the detector only if they have lawful access to the relevant page images.

To rerun the detector on the original evaluation set, place image files with filenames matching those listed in `data/corpus_manifest.csv` into an `images/` directory, then run the detector script.

Because the source images are not distributed, this step cannot be completed from the repository alone.

## 4. Install dependencies

Create and activate a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

The expected Python dependencies are minimal:

```text
opencv-python
numpy
```

The evaluation script uses only the Python standard library.

## 5. Reproducing the evaluation from included CSV files

To reproduce the evaluation from the included gold-standard and prediction CSV files, run:

```bash
python evaluate_panels.py data/gold_annotations.csv data/predictions.csv --iou-threshold 0.5
```

The evaluation compares each predicted bounding box against the manually annotated gold-standard bounding boxes using an intersection-over-union threshold of `0.5`.

A predicted box is counted as a true positive when it matches a gold-standard box at or above the IoU threshold according to the matching logic implemented in `evaluate_panels.py`.

## 6. Expected aggregate counts

The current included CSV files represent the following aggregate counts:

```text
pages_evaluated: 100
gold_boxes: 472
predicted_boxes: 302
true_positives: 299
false_positives: 3
false_negatives: 173
```

These values can be checked by:

- counting rows in `data/gold_annotations.csv`;
- counting rows in `data/predictions.csv`;
- summing `tp`, `fp`, and `fn` in `data/per_page_results.csv`;
- confirming that `data/per_page_results.csv` contains one row for each evaluated page.

## 7. Expected metrics

From the aggregate counts above, the main evaluation metrics are:

```text
precision: 0.990
recall: 0.633
f1: 0.773
```

These are calculated as:

```text
precision = true_positives / (true_positives + false_positives)
recall = true_positives / (true_positives + false_negatives)
f1 = 2 * precision * recall / (precision + recall)
```

Page-level panel-count accuracy is calculated as the proportion of pages in `data/per_page_results.csv` where:

```text
count_diff = 0
```

In the current data, page-level panel-count accuracy is:

```text
0.29
```

## 8. Rerunning the detector with lawful access to images

Readers who have lawful access to the evaluated page images can rerun the detector.

Place the images in a local directory such as:

```text
images/
```

The filenames should match the values in the `image_filename_used_in_study` column of:

```text
data/corpus_manifest.csv
```

Then run:

```bash
python detect_panels.py images/ --csv data/predictions.csv
```

For local visual inspection, overlays can be generated with:

```bash
python detect_panels.py images/ --csv data/predictions.csv --draw-dir overlays/
```

Overlay images are not included in this repository because they are derived from copyrighted page images.

## 9. Running the detector on other images

The detector can also be run on other lawful image files.

For a directory of images:

```bash
python detect_panels.py images/ --csv data/predictions.csv
```

For a single image:

```bash
python detect_panels.py images/example_page.jpg
```

For a glob pattern:

```bash
python detect_panels.py "images/*.jpg" --csv data/predictions.csv
```

The detector supports common image formats, including:

```text
.jpg
.jpeg
.png
.tif
.tiff
.bmp
.webp
```

## 10. Recreating the gold-standard CSV from CVAT XML

Manual annotations were created in CVAT and converted to CSV for evaluation.

The conversion file is:

```text
cvat2csv.xsl
```

The expected output format is:

```csv
image_filename,x1,y1,x2,y2
```

The stylesheet is written for XSLT processing. Use an appropriate XSLT processor to convert a CVAT XML export into the CSV format used by the evaluation script.

Because command-line XSLT tools differ by platform, consult the documentation for your chosen XSLT processor. The important requirement is that the output CSV contain one row per panel box in the expected five-column format.

## 11. Filename consistency

Filenames must match across the manifest, gold-standard annotations, predictions, and per-page results.

Relevant files:

```text
data/corpus_manifest.csv
data/gold_annotations.csv
data/predictions.csv
data/per_page_results.csv
```

In the current data:

- all 100 images in `data/gold_annotations.csv` appear in `data/corpus_manifest.csv`;
- all 100 images in `data/per_page_results.csv` appear in `data/corpus_manifest.csv`;
- all 90 images in `data/predictions.csv` appear in `data/corpus_manifest.csv`;
- the 10 evaluated pages with no predictions appear in `data/per_page_results.csv` but not in `data/predictions.csv`.

The detector and evaluator expect matching image basenames such as:

```text
FF006_03.jpg
```

not full paths such as:

```text
/Users/example/project/images/FF006_03.jpg
```

## 12. Detector parameters

The detector parameters are defined directly in:

```text
detect_panels.py
```

The released script is the authoritative record of the detector configuration used to generate the included prediction CSV.

Key settings include:

- Canny edge detection with thresholds `60` and `180`;
- dilation with a `3 × 3` kernel;
- morphological closing with a `5 × 5` rectangular kernel;
- contour retrieval using `cv2.RETR_TREE`;
- candidate filtering by area, polygon approximation, convexity, and minimum bounding-box size;
- removal of page-border detections;
- removal of small contained boxes;
- non-maximum suppression with an IoU threshold of `0.88`.

## 13. Why the repository is not fully self-contained

A fully self-contained reproduction package would include the page images used in the original experiment.

This repository does not include those images for copyright reasons. As a result, readers cannot rerun the detector on the original pages unless they obtain the relevant images independently.

However, the repository does include the files needed to inspect and reproduce the numerical evaluation:

```text
gold-standard boxes
predicted boxes
per-page results
evaluation code
annotation guidelines
data-format documentation
```

This makes the evaluation transparent while avoiding redistribution of copyrighted comic-book page images.

## 14. Suggested verification checklist

To verify the repository contents, check that:

- [ ] `data/corpus_manifest.csv` contains 100 rows.
- [ ] `data/gold_annotations.csv` contains 472 rows.
- [ ] `data/predictions.csv` contains 302 rows.
- [ ] `data/per_page_results.csv` contains 100 rows.
- [ ] all images in `gold_annotations.csv` appear in `corpus_manifest.csv`;
- [ ] all images in `per_page_results.csv` appear in `corpus_manifest.csv`;
- [ ] all images in `predictions.csv` appear in `corpus_manifest.csv`;
- [ ] summing `tp`, `fp`, and `fn` in `per_page_results.csv` gives 299, 3, and 173;
- [ ] the evaluation script reproduces the reported precision, recall, and F1 scores.

## 15. Interpreting differences after rerunning detection

If the detector is rerun on different scans, different image resolutions, different crops, or differently named files, the predictions may not exactly match the included `data/predictions.csv`.

Differences may arise from:

- scan resolution;
- page cropping;
- page rotation or skew;
- image compression;
- color correction;
- border visibility;
- missing pages;
- filename mismatches;
- OpenCV version differences.

For this reason, the included `data/predictions.csv` should be treated as the prediction output used for the paper’s reported evaluation, while reruns on independently obtained images should be treated as independent reproductions of the workflow.

## 16. Relationship to the paper

The repository is intended to accompany the paper by providing:

- the detector implementation;
- the evaluation implementation;
- the gold-standard annotation data used for evaluation;
- the detector prediction data used for evaluation;
- page-level evaluation results;
- documentation of annotation and data-format decisions.

The repository does not replace the methodological discussion in the paper. Instead, it provides supporting materials that make the method and evaluation more transparent.
