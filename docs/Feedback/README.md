# Canonical Feedback SVGs

Browse [Feedback by original Purple Book question number](../Artwork%20Index/Feedback/README.md), in numeric ranges of 50 questions. Edit artwork here, not the copies governed by the [generated Artwork contract](../Artwork/AGENTS.md). Option A-D placeholder filenames identify scaffolds, not completed teaching artwork. Verify the intended question, concept and catalogue record before editing. Follow [Drawing Library instructions](../AGENTS.md) and [folder ownership](../Organized%20Folders%20v1.md).

## Blank Feedback coverage

The 1,100 original Purple Book questions each have four answer options. The original 120 question families (491 authored SVG files at the documented blank-generation baseline) were preserved when the additional blanks were created. For the other 980 question families, 3,920 blank 163 × 204 SVG cards are stored in `Feedback/` as `Purple Book N - Option A - Feedback.svg` through Option D. The `Blank Feedback Catalogue v1.js` file registers these as `artworkStatus: 'blank'`; the site loads it before `Library App v1.js`. Do not mistake blank placeholders for completed teaching art. The 120 pre-existing question families are deliberately excluded even if their existing file counts differ from four; audit those separately before generating additional options. Re-running generation must not overwrite existing SVGs.

## Blank Feedback template correction

The generated 3,920 Option A-D placeholders use only the established Feedback card frame and divider: a 180 × 190 SVG viewBox, translated/scaled 163 × 204 inner frame with radius 11, and horizontal divider at the existing position. No additional dashed boxes, decorative panels, titles, subtitles or explanatory artwork. Existing authored cards are preserved.

## Visible Feedback catalogue and unfinished scaffolds

The live Drawing Library lists authored Feedback records, not the 3,920 generated blank Option A-D placeholder records. The blank SVG files and their catalogue remain in the repository as unfinished scaffolds, but they are not shown as teaching cards. For example, `Purple Book 147 - Option C - Feedback.svg` is a blank frame, not an authored explanation. The established stop-sign template applies to categorically wrong practices, while paired concepts and combined answer choices may be better represented by reusable concept cards rather than a literal one-card-per-letter structure. See the root [CLAUDE.md](../../CLAUDE.md) for the design decisions; no new work is implied by reading them.
