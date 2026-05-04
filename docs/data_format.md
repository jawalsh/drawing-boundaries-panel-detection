# Data Format

This document describes the tabular data formats used in the Kirby panel-detection baseline repository.

The repository uses CSV files to document the corpus, store manually annotated panel boxes, store predicted panel boxes, and report page-level evaluation results.

## 1. Coordinate system

All bounding boxes use pixel coordinates measured from the upper-left corner of the image.

```text
(0, 0) = upper-left corner of the image
x increases from left to right
y increases from top to bottom
```

Each bounding box is represented as four coordinate values:

```text
x1,y1,x2,y2
```

where:

```text
x1 = left edge of the box
y1 = top edge of the box
x2 = right edge of the box
y2 = bottom edge of the box
```

In other words:

```text
(x1, y1) = upper-left corner
(x2, y2) = lower-right corner
```

Coordinates are expressed in pixels.

## 2. Bounding-box CSV format

The basic bounding-box format is:

```csv
image_filename,x1,y1,x2,y2
```

Example:

```csv
FF006_03.jpg,24.10,76.90,950.32,1121.31
FF006_03.jpg,30.40,1129.40,951.90,1431.19
```

Each row represents one panel box.

The `image_filename` field should match the basename of the corresponding image file, not the full local file path.

For example, use:

```text
FF006_03.jpg
```

not:

```text
/Users/example/project/images/FF006_03.jpg
```

## 3. Header policy

The gold-standard annotation CSV and the prediction CSV do **not** include header rows.

This is intentional. Both files use rows in the following order:

```csv
image_filename,x1,y1,x2,y2
```

Depending on how the file is opened, spreadsheet software may display the first data row as if it were a header. It is not a header unless one has been manually added.

## 4. Gold-standard annotation CSV

The gold-standard annotation file stores the manually annotated panel boxes exported from CVAT and converted to CSV.

Current filename:

```text
data/gold_annotations.csv
```

Expected format:

```csv
image_filename,x1,y1,x2,y2
```

Example:

```csv
FF006_03.jpg,24.10,76.90,950.32,1121.31
FF006_03.jpg,30.40,1129.40,951.90,1431.19
```

Each row represents one manually annotated panel.

The current file contains:

```text
472 rows
100 unique page images
```

The gold-standard file is used as the reference set for evaluation.

## 5. Prediction CSV

The prediction file stores the detector’s predicted panel boxes.

Current filename:

```text
data/predictions.csv
```

Expected format:

```csv
image_filename,x1,y1,x2,y2
```

Example:

```csv
FF006_03.jpg,666.00,843.00,922.00,1099.00
FF006_04.jpg,46.00,79.00,358.00,563.00
```

Each row represents one predicted panel.

The current file contains:

```text
302 rows
90 unique page images with at least one predicted panel
```

Pages with no predicted panels do not appear in `predictions.csv`.

The prediction file is produced by running:

```bash
python detect_panels.py images/ --csv data/predictions.csv
```

## 6. Corpus manifest

The corpus manifest identifies the page images used in the evaluation set without redistributing the images themselves.

Current filename:

```text
data/corpus_manifest.csv
```

Current fields:

```csv
item_id,series,issue,cover_date,publisher,sequence_id,visible_page_number,image_filename_used_in_study
```

Example:

```csv
item_id,series,issue,cover_date,publisher,sequence_id,visible_page_number,image_filename_used_in_study
pg001,Fantastic Four,6,September 1962,Marvel,3,1,FF006_03.jpg
pg002,Fantastic Four,6,September 1962,Marvel,4,2,FF006_04.jpg
```

The current file contains:

```text
100 rows
100 unique page images
10 pages from each of 10 comic-book issues
```

### Field definitions

```text
item_id
```

A stable local identifier for the evaluated page. In the current manifest, these are sequential identifiers such as `pg001`, `pg002`, and so on.

```text
series
```

The series title.

```text
issue
```

The issue number.

```text
cover_date
```

The cover date printed or conventionally associated with the issue.

```text
publisher
```

The publisher of the issue.

```text
sequence_id
```

The local order of the page image within the source issue or local dataset.

This is not necessarily the same as a printed page number.

```text
visible_page_number
```

The page number visible on the page, if any.

This field is descriptive rather than authoritative. Many comics number only story pages, omit page numbers from advertisements or paratextual pages, restart numbering across multiple stories, or include pages with no visible number.

```text
image_filename_used_in_study
```

The basename of the local image file used in the study. This field corresponds to the `image_filename` value used in `gold_annotations.csv` and `predictions.csv`.

## 7. Why printed page numbers are not primary identifiers

Printed page numbers in periodical comics are inconsistent.

A comic may number only story pages, omit advertisements or editorial pages from numbering, restart numbering for backup stories, or include multiple pages with the same printed number. Some pages have no visible page number at all. In addition, this study was conducted from digital page images rather than from a complete physical collation of every issue.

For this reason, the corpus manifest uses `item_id`, `sequence_id`, and `image_filename_used_in_study` as the main page identifiers. The `visible_page_number` field records printed page numbers only when they are visible and useful.

## 8. Per-page results CSV

The per-page results file summarizes evaluation performance page by page.

Current filename:

```text
data/per_page_results.csv
```

Current fields:

```csv
image,gold_count,pred_count,count_diff,tp,fp,fn,matched
```

Example:

```csv
image,gold_count,pred_count,count_diff,tp,fp,fn,matched
FF006_03.jpg,2,1,-1,0,1,2,0
FF006_04.jpg,8,7,-1,6,1,2,6
```

The current file contains:

```text
100 rows
one row for each evaluated page image
```

### Field definitions

```text
image
```

The page image being evaluated. This field corresponds to `image_filename_used_in_study` in `corpus_manifest.csv` and to `image_filename` in the gold-standard and prediction CSV files.

```text
gold_count
```

The number of manually annotated panel boxes on that page.

```text
pred_count
```

The number of panel boxes predicted by the detector on that page.

```text
count_diff
```

The difference between the predicted panel count and the gold-standard panel count:

```text
pred_count - gold_count
```

A negative value means the detector predicted fewer panels than were manually annotated. A positive value means the detector predicted more panels than were manually annotated.

```text
tp
```

The number of true positives on that page: predicted boxes that successfully matched manually annotated boxes.

```text
fp
```

The number of false positives on that page: predicted boxes that did not match a manually annotated panel.

```text
fn
```

The number of false negatives on that page: manually annotated panels that the detector missed.

```text
matched
```

The number of matched predicted/gold box pairs on that page. In the current evaluation output, this is equivalent to `tp`.

## 9. Aggregate values represented by the current CSV files

The current CSV files represent the following aggregate counts:

```text
pages_evaluated: 100
gold_boxes: 472
predicted_boxes: 302
true_positives: 299
false_positives: 3
false_negatives: 173
```

These values can be checked by summing the relevant columns in `per_page_results.csv` and counting rows in the gold-standard and prediction CSV files.

## 10. Metrics summary CSV

If included, the metrics summary file should record the aggregate evaluation results reported in the paper.

Recommended filename:

```text
results/metrics_summary.csv
```

Recommended format:

```csv
metric,value
```

Example:

```csv
metric,value
pages_evaluated,100
gold_boxes,472
predicted_boxes,302
true_positives,299
false_positives,3
false_negatives,173
precision,0.990
recall,0.633
f1,0.773
page_level_count_accuracy,0.29
```

The precision, recall, and F1 values above are derived from the current aggregate counts:

```text
precision = true_positives / (true_positives + false_positives)
recall = true_positives / (true_positives + false_negatives)
f1 = 2 * precision * recall / (precision + recall)
```

The page-level panel-count accuracy is the proportion of pages for which `count_diff` is `0`.

## 11. CVAT XML conversion

Manual annotations were created in CVAT and converted to the CSV format used by the evaluation script.

The conversion workflow produces rows in this format:

```csv
image_filename,x1,y1,x2,y2
```

The converted gold-standard CSV should use the same filenames and coordinate system as the prediction CSV.

## 12. Filename consistency

Filenames must match across:

```text
data/corpus_manifest.csv
data/gold_annotations.csv
data/predictions.csv
data/per_page_results.csv
```

In the current data files:

- all 100 images in `gold_annotations.csv` appear in `corpus_manifest.csv`;
- all 100 images in `per_page_results.csv` appear in `corpus_manifest.csv`;
- all 90 images in `predictions.csv` appear in `corpus_manifest.csv`;
- the 10 evaluated pages with no predictions appear in `per_page_results.csv` but not in `predictions.csv`.

For example, this filename:

```text
FF006_03.jpg
```

should be written the same way in all relevant files.

Avoid mixing:

```text
FF006_03.jpg
ff006_03.jpg
images/FF006_03.jpg
/absolute/path/to/FF006_03.jpg
```

The evaluation workflow expects matching image filenames.

## 13. Missing or excluded images

The repository does not include copyrighted comic-book page images.

The absence of an image file from the repository does not mean that the image was absent from the study. The image filenames in `data/corpus_manifest.csv` identify the local image files used during the experiment.

Readers with lawful access to the relevant images can reproduce the detection workflow by placing image files with matching filenames in the expected input directory.

## 14. Recommended directory structure

```text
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

## 15. Reproducibility

For reproduction constraints and instructions, see `docs/reproduction_notes.md`.