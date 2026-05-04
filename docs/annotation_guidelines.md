# Annotation Guidelines

These guidelines document the annotation policy used to create the manually annotated panel boxes for the Kirby panel-detection baseline study.

The goal of the annotation process is to create a consistent gold-standard dataset for evaluating a classical computer-vision panel detector. The detector tested in this project identifies rectangular bounding boxes, so the annotation policy records panels as rectangular regions even when the visual boundaries of a panel are incomplete, interrupted, or implied.

## 1. Purpose

The annotations are intended to support evaluation of automated panel detection.

They are not a complete scholarly encoding of every page element. They do not attempt to identify every caption, speech balloon, sound effect, figure, decorative frame, advertisement, title logo, or paratextual feature. Instead, they identify the interpreted panel units against which the detector’s predicted panel boxes are evaluated.

The central annotation question is:

> Does this region function as a distinct panel unit in the page’s sequence?

This question is more important than whether the region is fully enclosed by a visible border.

## 2. Annotation tool

Annotations were created using the Computer Vision Annotation Tool (CVAT).

Use a single label:

```text
panel
```

Each annotation should be drawn as a rectangular bounding box around one interpreted panel unit.

## 3. Bounding-box format

Each panel is represented as a rectangular bounding box.

The exported CSV format is:

```csv
image_filename,x1,y1,x2,y2
```

where:

```text
(x1, y1) = upper-left corner of the box
(x2, y2) = lower-right corner of the box
```

Coordinates are measured in pixels from the upper-left corner of the image.

## 4. General rule

Annotate each distinct panel as one rectangular bounding box.

A panel may be defined by:

- a visible border
- gutters or surrounding whitespace
- the visual grouping of image and text
- narrative sequence
- reading order
- page composition
- an implied boundary

A panel does **not** need to have a complete border on all four sides in order to be annotated.

## 5. What counts as a panel

Annotate a region as a panel when it functions as a discrete narrative or visual unit in the page sequence.

Typical panels include:

- bordered rectangular image areas
- open panels with one or more missing borders
- panels whose borders are interrupted by figures, balloons, captions, or sound effects
- splash pages when the whole page functions as one narrative/visual unit
- panel regions that include caption text or title text as part of the same narrative/visual unit

## 6. What does not count as a panel by itself

Do **not** annotate the following as separate panels unless they clearly function as independent panel units:

- caption boxes
- title banners
- logos
- issue titles
- sound effects
- speech balloons
- thought balloons
- narration boxes
- advertisements
- editorial text
- page numbers
- decorative frames
- interior rectangular objects within artwork
- architectural shapes or signs
- isolated text blocks that do not function as panels

These features may be included inside a panel bounding box when they are part of the panel unit, but they should not usually receive separate `panel` annotations.

## 7. Regular bordered panels

For a conventional bordered panel, draw the bounding box around the visible panel boundary.

Include the full panel region, including:

- border line
- image area
- captions inside the panel
- balloons inside the panel
- sound effects inside the panel
- other visual elements contained within the panel

Do not crop tightly around the artwork if the panel border defines a larger region.

## 8. Open or incomplete panels

Some panels lack a complete border on one or more sides.

Annotate these panels if they function as distinct units in the page sequence.

When a border is missing, interrupted, or implied, estimate the bounding box according to the panel’s visual and narrative extent. Use neighboring gutters, alignment with other panels, captions, artwork boundaries, and reading order to infer the likely panel region.

The bounding box should represent the interpreted panel unit rather than only the visible fragments of the border.

## 9. Floating captions and captions adjacent to artwork

When a caption appears within, above, below, or adjacent to bordered artwork and functions with that artwork as a single narrative or visual unit, include the caption within the panel’s bounding box.

Do **not** annotate the caption separately.

This rule is especially important for pages where a caption floats above or below a partially bordered image area. In such cases, the annotation should include the complete artwork-and-caption unit, even if no continuous border encloses both elements.

Use the following principle:

> If the caption and image operate together as one panel in the reading sequence, annotate them together as one panel.

## 10. Captions inside larger panels

If a caption box appears inside a larger panel, include it within the larger panel’s bounding box.

Do not create a separate panel annotation for the caption box unless the caption box clearly functions as a separate panel unit.

This distinction matters because a contour-based detector may mistake internal caption boxes for panels. The gold-standard annotation should represent panel structure, not merely rectangular page elements.

## 11. Text-only terminal panels and editorial-note panels

In a small number of cases, a page may include a text-only concluding unit, teaser, or editorial note that contains no artwork, characters, or speech balloons. These units may include closing language, next-issue teasers, editorial address to the reader, or other caption-like text.

Annotate such a unit as a `panel` when it functions as a distinct panel in the page sequence rather than as unrelated paratext.

This rule applies when most or all of the following conditions are met:

- the text occupies a discrete region of the page;
- the region is framed by explicit borders, implied borders, surrounding gutters, or clear compositional separation;
- the text is part of the story page’s sequential reading experience;
- the unit functions like a caption, editorial aside, or concluding narrative beat;
- a human reader would plausibly read it as the final panel or terminal unit of the page sequence.

This is an exception to the general rule that caption boxes, editorial text, and isolated text blocks are not annotated separately. The reason for the exception is functional: when a text-only region occupies the structural position of a panel and participates in the page’s sequence, it should be treated as a panel unit for this evaluation.

For example, a final bordered or implied-bordered text block announcing the next issue may be annotated as a panel if it appears where a final panel would normally appear and completes the page’s reading sequence.

Do **not** annotate every text block as a panel. Text-only units should be annotated only when they function as panel-like sequential units. Ordinary credits, page numbers, letters-page material, advertisements, editorial columns, house ads, and decorative or promotional text that is not integrated into the page sequence should not be annotated as panels.

Use the following principle:

> If a text-only region functions as a panel in the page’s reading sequence, annotate it as a panel; if it functions only as paratext, do not annotate it as a panel.

## 12. Speech balloons, thought balloons, and sound effects

Speech balloons, thought balloons, and sound effects are not annotated as panels.

If they appear inside a panel, include them within the panel’s bounding box.

If they extend beyond a panel border into a gutter or adjacent space, annotate the panel according to the full interpreted panel unit. Do not create separate annotations for the balloon or sound effect.

If a balloon or sound effect interrupts a border, do not split the panel into multiple annotations.

## 13. Gutters and interrupted gutters

Gutters help define panel boundaries, but they may be interrupted by figures, balloons, captions, sound effects, or graphic effects.

When gutters are interrupted, annotate according to the interpreted panel unit rather than only the visible white space.

Do not treat an interrupted gutter as evidence that two panels have merged unless the page design clearly makes them function as a single panel.

## 14. Splash pages

Annotate a splash page as one panel when the whole page functions as a single image or narrative unit.

The bounding box should include the full splash image area and any title/caption elements that function as part of that splash unit.

Do not annotate separate subregions within a splash page unless they clearly function as distinct panels.

## 15. Inset panels

The current evaluation set did not include clear examples of inset panels, so inset-panel annotation was not part of the reported evaluation.

For future annotation, use the following provisional rule:

- If an inset functions as a distinct narrative panel embedded within a larger image field, annotate it as a separate panel.
- If the surrounding image field also functions as a panel, annotate it separately as its own panel.
- Avoid double-counting decorative boxes, captions, or interior rectangular elements that do not function as narrative panels.

Because inset panels introduce overlapping or nested panel structures, any future use of this rule should be documented separately.

## 16. Non-rectangular panels

The current evaluation set does not include clearly non-rectangular panels.

Because the baseline detector evaluates rectangular bounding boxes, all annotations in the current dataset are rectangular boxes. If a future dataset includes non-rectangular panels, annotate them either:

1. as rectangular bounding boxes around the full panel extent, for compatibility with the current evaluation method; or
2. with polygonal annotations, if the detection and evaluation workflow is extended to support polygonal panel regions.

Do not mix these approaches without documenting the change.

## 17. Bleed panels

A bleed panel is a panel whose artwork extends to the edge of the page or beyond the usual margin.

When a bleed panel functions as a distinct panel unit, annotate the visible extent of that panel within the image.

If the panel extends to the edge of the scanned page, the bounding box may extend to the image boundary.

Do not exclude edge-touching regions merely because they do not have a visible border.

## 18. Title banners, logos, and story titles

Title banners, logos, and story titles are not annotated as panels by themselves.

Include a title area inside a panel bounding box only when it functions as part of the same panel unit as the artwork.

If a title banner is paratextual or decorative rather than part of a narrative panel, do not annotate it as a panel.

## 19. Excluded page types

The evaluation set is limited to story pages. Advertisements, covers, letters pages, editorial pages, and other paratextual pages were excluded from the annotated evaluation set.

Because the goal of the study is to evaluate panel detection in sequential comics page layouts, the annotation guidelines focus on story pages and story-page panel units. Paratextual pages may contain comics-like boxes, illustrations, captions, or promotional text, but those page types were not included in the reported evaluation.

For corpus documentation, excluded page types may be recorded in a corpus manifest or project notes when relevant, but they are not part of the gold-standard panel annotations used for this evaluation.

## 20. Ambiguous cases

Some panel boundaries are interpretive.

When a case is ambiguous, resolve the annotation according to narrative and visual function:

```text
Does the region operate as a distinct panel in the page’s sequence?
```

Consider:

- reading order
- visual grouping
- gutters
- alignment with neighboring panels
- caption placement
- whether artwork and text function together
- whether the region contributes a distinct narrative moment
- whether a human reader would likely treat the region as one panel

Do not rely only on the presence or absence of a closed border.

## 21. Consistency rule

When similar cases recur, annotate them consistently.

For example:

- If floating captions are included with their associated artwork on one page, include comparable floating captions with their associated artwork on other pages.
- If internal caption boxes are not annotated separately on one page, do not annotate similar internal caption boxes separately on other pages.
- If open panels are annotated according to their inferred extent, apply the same principle across the dataset.

Consistency is more important than perfect certainty in difficult cases.

## 22. Annotation granularity

Each annotation should correspond to one panel unit.

Avoid:

- splitting one panel into multiple boxes because its border is interrupted
- annotating internal rectangular elements as separate panels
- annotating captions separately from the artwork they narrate
- merging adjacent panels only because a figure, balloon, or sound effect crosses the gutter

The annotation should model the page’s panel structure, not merely its visible contours.

## 23. Relationship to detector evaluation

These annotations serve as the gold standard for evaluating predicted panel boxes.

The detector is expected to succeed most often on panels with:

- strong borders
- regular gutters
- closed rectangular contours
- visually discrete panel regions

The detector is expected to have more difficulty with:

- open panels
- broken borders
- interrupted gutters
- floating captions
- word balloons crossing panel boundaries
- sound effects crossing gutters
- visually integrated page compositions
- implied rather than drawn panel boundaries

The annotations should not be adjusted to make the detector look better. They should represent human interpretation of panel structure.

## 24. Quality-control checklist

Before exporting annotations, check each page for the following:

- [ ] Every interpreted panel unit has one `panel` annotation.
- [ ] Captions that function with artwork as one panel are included in that panel’s box.
- [ ] Caption boxes, balloons, sound effects, logos, and decorative rectangles are not annotated separately unless they function as panels.
- [ ] Splash pages are annotated as one panel when the whole page functions as one image unit.
- [ ] Open or incomplete panels are annotated according to inferred panel extent.
- [ ] No obvious duplicate boxes are present.
- [ ] No accidentally copied boxes appear on the wrong page/frame.
- [ ] The label is `panel` for every panel annotation.
- [ ] Bounding boxes are reasonably aligned with the full visual/narrative panel unit.
- [ ] Ambiguous decisions are noted if they may affect later interpretation.

## 25. Export format

Export annotations from CVAT and convert them to CSV for evaluation.

The expected CSV format is:

```csv
image_filename,x1,y1,x2,y2
```

The prediction CSV and gold-standard CSV should use the same coordinate system and filename convention.

The evaluation script compares predicted boxes against gold-standard boxes using bounding-box overlap.

## 26. Notes field for difficult cases

When maintaining a corpus manifest or annotation log, use a notes field to record difficult or ambiguous decisions.

Examples:

```text
floating caption included with upper panel
open lower border; box estimated from neighboring gutter alignment
splash page annotated as one panel
title banner not annotated separately
balloon crosses gutter; panels remain separate
possible inset structure; not annotated as inset in current dataset
```

These notes are not required for every page, but they are useful for error analysis and future dataset expansion.

## 27. Version note

These guidelines describe the annotation policy for the rectangular panel-detection baseline study.

They are designed for a first-pass evaluation of a contour-based detector and should be revised if future work adds:

- polygonal panel annotation
- non-rectangular panels
- inset-panel evaluation
- balloon detection
- reading-order annotation
- page-region classification
- multi-label annotation of captions, sound effects, gutters, or paratextual elements
