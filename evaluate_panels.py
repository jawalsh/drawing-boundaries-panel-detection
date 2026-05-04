#!/usr/bin/env python3

import csv
import argparse
from collections import defaultdict


def load_boxes(path):
    """
    Load CSV with no header:
    image_filename,x1,y1,x2,y2
    Returns: dict[filename] = list of (x1,y1,x2,y2)
    """
    data = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row_num, row in enumerate(reader, start=1):
            if not row or all(not cell.strip() for cell in row):
                continue
            if len(row) != 5:
                raise ValueError(
                    f"{path}, row {row_num}: expected 5 columns, got {len(row)}: {row}"
                )
            image = row[0].strip()
            try:
                x1 = float(row[1])
                y1 = float(row[2])
                x2 = float(row[3])
                y2 = float(row[4])
            except ValueError:
                raise ValueError(
                    f"{path}, row {row_num}: coordinates must be numeric: {row}"
                )
            data[image].append((x1, y1, x2, y2))
    return dict(data)


def area(box):
    x1, y1, x2, y2 = box
    return max(0.0, x2 - x1) * max(0.0, y2 - y1)


def iou(box_a, box_b):
    ax1, ay1, ax2, ay2 = box_a
    bx1, by1, bx2, by2 = box_b

    inter_x1 = max(ax1, bx1)
    inter_y1 = max(ay1, by1)
    inter_x2 = min(ax2, bx2)
    inter_y2 = min(ay2, by2)

    inter_w = max(0.0, inter_x2 - inter_x1)
    inter_h = max(0.0, inter_y2 - inter_y1)
    inter_area = inter_w * inter_h

    union = area(box_a) + area(box_b) - inter_area
    if union <= 0:
        return 0.0
    return inter_area / union


def match_boxes(gold_boxes, pred_boxes, iou_threshold=0.5):
    """
    Greedy one-to-one matching by highest IoU above threshold.
    Returns:
      tp, fp, fn, matches
    where matches is a list of (gold_index, pred_index, iou_value)
    """
    candidates = []
    for gi, g in enumerate(gold_boxes):
        for pi, p in enumerate(pred_boxes):
            score = iou(g, p)
            if score >= iou_threshold:
                candidates.append((score, gi, pi))

    candidates.sort(reverse=True, key=lambda x: x[0])

    matched_gold = set()
    matched_pred = set()
    matches = []

    for score, gi, pi in candidates:
        if gi in matched_gold or pi in matched_pred:
            continue
        matched_gold.add(gi)
        matched_pred.add(pi)
        matches.append((gi, pi, score))

    tp = len(matches)
    fp = len(pred_boxes) - tp
    fn = len(gold_boxes) - tp
    return tp, fp, fn, matches


def safe_div(num, den):
    return num / den if den else 0.0


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate predicted panel boxes against gold annotations."
    )
    parser.add_argument("gold_csv", help="Gold annotations CSV")
    parser.add_argument("pred_csv", help="Predictions CSV")
    parser.add_argument(
        "--iou",
        type=float,
        default=0.5,
        help="IoU threshold for a match (default: 0.5)",
    )
    parser.add_argument(
        "--per-page-out",
        help="Optional CSV path for per-page results",
    )
    parser.add_argument(
        "--infographic-data",
        help="Optional CSV path for infographic summary data",
    )
    args = parser.parse_args()

    gold = load_boxes(args.gold_csv)
    preds = load_boxes(args.pred_csv)

    all_pages = sorted(set(gold.keys()) | set(preds.keys()))

    total_tp = 0
    total_fp = 0
    total_fn = 0
    exact_count_pages = 0
    per_page_rows = []

    for page in all_pages:
        gold_boxes = gold.get(page, [])
        pred_boxes = preds.get(page, [])

        tp, fp, fn, matches = match_boxes(
            gold_boxes, pred_boxes, iou_threshold=args.iou
        )

        gold_count = len(gold_boxes)
        pred_count = len(pred_boxes)
        count_diff = pred_count - gold_count
        exact_count = gold_count == pred_count

        if exact_count:
            exact_count_pages += 1

        total_tp += tp
        total_fp += fp
        total_fn += fn

        per_page_rows.append(
            {
                "image": page,
                "gold_count": gold_count,
                "pred_count": pred_count,
                "count_diff": count_diff,
                "tp": tp,
                "fp": fp,
                "fn": fn,
                "matched": len(matches),
            }
        )

    precision = safe_div(total_tp, total_tp + total_fp)
    recall = safe_div(total_tp, total_tp + total_fn)
    f1 = safe_div(2 * precision * recall, precision + recall)
    page_count_accuracy = safe_div(exact_count_pages, len(all_pages))

    print("=== Overall results ===")
    print(f"Pages evaluated:        {len(all_pages)}")
    print(f"Gold boxes:             {sum(len(v) for v in gold.values())}")
    print(f"Predicted boxes:        {sum(len(v) for v in preds.values())}")
    print(f"True positives:         {total_tp}")
    print(f"False positives:        {total_fp}")
    print(f"False negatives:        {total_fn}")
    print(f"Precision:              {precision:.4f}")
    print(f"Recall:                 {recall:.4f}")
    print(f"F1:                     {f1:.4f}")
    print(f"Page count accuracy:    {page_count_accuracy:.4f}")
    print()

    print("=== Per-page summary ===")
    for row in per_page_rows:
        print(
            f"{row['image']}: "
            f"gold={row['gold_count']} pred={row['pred_count']} "
            f"tp={row['tp']} fp={row['fp']} fn={row['fn']}"
        )

    if args.per_page_out:
        with open(args.per_page_out, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=[
                    "image",
                    "gold_count",
                    "pred_count",
                    "count_diff",
                    "tp",
                    "fp",
                    "fn",
                    "matched",
                ],
            )
            writer.writeheader()
            writer.writerows(per_page_rows)
        print()
        print(f"Wrote per-page report to: {args.per_page_out}")

    if args.infographic_data:
        with open(args.infographic_data, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["metric", "value"])
            writer.writerow(["Pages evaluated", len(all_pages)])
            writer.writerow(["Gold boxes", sum(len(v) for v in gold.values())])
            writer.writerow(["Predicted boxes", sum(len(v) for v in preds.values())])
            writer.writerow(["True positives", total_tp])
            writer.writerow(["False positives", total_fp])
            writer.writerow(["False negatives", total_fn])
            writer.writerow(["Precision", f"{precision:.4f}"])
            writer.writerow(["Recall", f"{recall:.4f}"])
            writer.writerow(["F1", f"{f1:.4f}"])
            writer.writerow(["Page count accuracy", f"{page_count_accuracy:.4f}"])
        print()
        print(f"Wrote infographic data to: {args.infographic_data}")


if __name__ == "__main__":
    main()
