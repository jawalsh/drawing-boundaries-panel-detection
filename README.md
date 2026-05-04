# Kirby Panel Detection Baseline

This repository contains code and evaluation materials for “Drawing Boundaries: Evaluating a Heuristic Baseline for Panel Detection in Jack Kirby Comics,” an exploratory study of automated panel detection in comic-book pages drawn by Jack Kirby.

This repository follows common research-data and research-software sharing practices by providing the code, environment information, data schemas, corpus manifest, annotation guidelines, prediction outputs, evaluation scripts, and derived evaluation results needed to inspect and reproduce the reported numerical evaluation.

The repository does **not** include the evaluated page images or image overlays, because the underlying comic-book pages are copyrighted. The exclusion of images is intentional and does not indicate that the images were absent from the original experiment.

## Repository contents

```text
detect_panels.py
evaluate_panels.py
cvat2csv.xsl
requirements.txt
LICENSE
README.md
data/
  corpus_manifest.csv
  gold_annotations.csv
  predictions.csv
  per_page_results.csv
results/
  metrics_summary.csv
docs/
  annotation_guidelines.md
  data_format.md
  reproduction_notes.md
  copyright_note.md
```

## Files

```text
detect_panels.py
```

Runs the classical computer-vision panel detector and writes predicted panel boxes.

```text
evaluate_panels.py
```

Compares predicted panel boxes against manually annotated gold-standard boxes and reports precision, recall, F1, and page-level panel-count accuracy.

```text
cvat2csv.xsl
```

Converts CVAT XML annotation exports into the five-column CSV format expected by the evaluation script.

```text
requirements.txt
```

Lists the Python packages required by the detector.

```text
data/corpus_manifest.csv
```

Identifies the 100 evaluated page images without redistributing the images themselves.

```text
data/gold_annotations.csv
```

Contains the manually annotated gold-standard panel boxes.

```text
data/predictions.csv
```

Contains the detector-predicted panel boxes used for the reported evaluation.

```text
data/per_page_results.csv
```

Contains page-level evaluation counts for each evaluated page.

```text
results/metrics_summary.csv
```

Contains the aggregate evaluation results.

```text
docs/
```

Contains documentation of annotation guidelines, data formats, reproduction constraints, and copyright limitations.

## Installation

The Python scripts require Python 3.

Create and activate a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

The detector requires OpenCV and NumPy. The evaluation script uses only the Python standard library.

The CVAT XML-to-CSV conversion stylesheet, `cvat2csv.xsl`, should be run with an XSLT processor appropriate to the stylesheet version.

## Running the detector

Readers with lawful access to the relevant comic-book page images may reproduce the detection workflow by placing image files with the filenames listed in `data/corpus_manifest.csv` into an `images/` directory and running:

```bash
python detect_panels.py images/ --csv data/predictions.csv
```

For a single image, the detector can also print detections to the terminal:

```bash
python detect_panels.py images/example_page.jpg
```

For a glob pattern:

```bash
python detect_panels.py "images/*.jpg" --csv data/predictions.csv
```

To generate overlay images for local inspection, use:

```bash
python detect_panels.py images/ --csv data/predictions.csv --draw-dir overlays/
```

Overlay images are not included in this repository because they are derived from copyrighted comic-book page images.

## Detector output format

The detector writes one row per predicted panel box.

The CSV format is:

```csv
image_filename,x1,y1,x2,y2
```

The prediction CSV does **not** include a header row.

Coordinates are pixel values measured from the upper-left corner of the image:

```text
(x1, y1) = upper-left corner of the rectangular bounding box
(x2, y2) = lower-right corner of the rectangular bounding box
```

## Running the evaluation

The reported evaluation metrics can be reproduced from the included annotation and prediction CSV files by running:

```bash
python evaluate_panels.py data/gold_annotations.csv data/predictions.csv --iou 0.5
```

To write a new per-page results CSV, use:

```bash
python evaluate_panels.py data/gold_annotations.csv data/predictions.csv --iou 0.5 --per-page-out data/per_page_results.csv
```

To write a new summary CSV, use:

```bash
python evaluate_panels.py data/gold_annotations.csv data/predictions.csv --iou 0.5 --infographic-data results/metrics_summary.csv
```

The evaluation compares each predicted bounding box against the manually annotated gold-standard bounding boxes using an intersection-over-union threshold of `0.5`.

The evaluation script uses greedy one-to-one matching by IoU. A predicted box is counted as a true positive when it matches a gold-standard box at or above the specified IoU threshold.

## Current evaluation results

The included CSV files represent the following aggregate counts:

```text
pages_evaluated: 100
gold_boxes: 472
predicted_boxes: 302
true_positives: 299
false_positives: 3
false_negatives: 173
precision: 0.9901
recall: 0.6335
f1: 0.7726
page_count_accuracy: 0.2700
```

These values are recorded in `results/metrics_summary.csv`.

## Per-page results

The file `data/per_page_results.csv` provides a page-by-page breakdown of the evaluation.

The current columns are:

```csv
image,gold_count,pred_count,count_diff,tp,fp,fn,matched
```

where:

```text
image       = image filename
gold_count  = number of manually annotated boxes on the page
pred_count  = number of predicted boxes on the page
count_diff  = pred_count - gold_count
tp          = true positives
fp          = false positives
fn          = false negatives
matched     = number of matched gold/prediction pairs
```

In the current evaluation output, `matched` is equivalent to `tp`.

## Detector parameters

The detector parameters are defined directly in `detect_panels.py`, especially in the `detect_panels_v22_refined()` function and related helper functions. The released version of the script is the authoritative record of the parameter settings used to generate the prediction CSV reported in the paper.

Key settings include:

- Canny edge detection with thresholds `60` and `180`
- dilation with a `3 × 3` kernel
- morphological closing with a `5 × 5` rectangular kernel
- contour retrieval using `cv2.RETR_TREE`
- candidate filtering by contour area, polygon approximation, convexity, and minimum bounding-box size
- removal of page-border detections
- removal of small contained boxes
- non-maximum suppression with an IoU threshold of `0.88`

## Data format

Bounding boxes are represented in CSV format as:

```csv
image_filename,x1,y1,x2,y2
```

where `(x1, y1)` is the upper-left corner of the rectangular bounding box and `(x2, y2)` is the lower-right corner.

For full data-format documentation, see:

```text
docs/data_format.md
```

## Corpus manifest

The file `data/corpus_manifest.csv` identifies the 100 page images used in the evaluation set without redistributing the images themselves.

The current manifest fields are:

```csv
item_id,series,issue,cover_date,publisher,sequence_id,visible_page_number,image_filename_used_in_study
```

Because comic-book page numbering is inconsistent, the manifest does not rely on printed page numbers as primary identifiers. Many periodical comics number only story pages, omit numbers from advertisements and other paratextual pages, restart numbering across separate stories, or contain pages with no visible number. For this reason, page images are identified primarily by local identifiers, sequence information, and filenames.

## CVAT annotation conversion

Manual annotations were created in CVAT and converted to the CSV format used by the evaluation script.

The file `cvat2csv.xsl` documents the conversion workflow from CVAT XML to the bounding-box CSV format:

```csv
image_filename,x1,y1,x2,y2
```

This conversion step is included so that readers can inspect how the CVAT annotations were transformed into the gold-standard data used for evaluation.

## Annotation guidelines

The file `docs/annotation_guidelines.md` documents the annotation rules used to create the gold-standard panel boxes.

These guidelines are important because panel annotation involves interpretive decisions, especially for:

- regular bordered panels
- open panels
- inset panels
- splash pages
- bleed panels
- floating captions
- title banners
- text-only terminal panels
- ambiguous or implied panel boundaries
- captions or text boxes inside larger panel regions

## Copyright note

This repository does not include copyrighted comic-book page images, full comic-book scans, page crops, panel crops, or image overlays derived from copyrighted pages.

The corpus manifest identifies the evaluated materials, and the code can be run by readers who have lawful access to the relevant images.

For more detail, see:

```text
docs/copyright_note.md
```

## Reproducibility note

Because the source images are not redistributed, this repository is not a completely self-contained reproduction package. It does, however, provide the detection code, evaluation code, annotation-conversion workflow, corpus manifest, prediction outputs, gold-standard annotation data, per-page results, and aggregate evaluation results needed to inspect the method and reproduce the reported metrics from the included CSV files.

Readers with lawful access to the relevant images can rerun the detector by placing image files with matching filenames in the expected input directory. Readers without access to the images can still inspect the code, review the prediction and annotation data, and reproduce the reported evaluation metrics from the included CSV files.

For fuller reproduction guidance, see:

```text
docs/reproduction_notes.md
```

## Citation

If you use this code or data, please cite the accompanying paper:

```text
[Citation information for paper]
```

## License

The code and documentation in this repository are released under the MIT License. See `LICENSE`.

For information about copyrighted comic-book images and materials not included in this repository, see `docs/copyright_note.md`.
