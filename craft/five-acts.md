# The Five Acts of Bookmaking (造书五幕方法论)

**Vibe Book** separates a book project into five verifiable acts. Each act has a clear boundary between **human editorial taste** and **AI / script automation**.

## Act I · Preserve the Raw Truth (原样封存)
- Mirror raw notes (Markdown, Yuque, Notion, Obsidian) and original-resolution photos into a read-only folder.
- Strip any CDN compression query parameters when downloading images so you keep print-grade originals.
- **Forbidden in Act I**: rewriting prose, summarizing paragraphs, renaming people, or discarding "messy" notes.

## Act II · Survey & Set the Voice (盘点与定调)
- Run an automated inventory: total entries, word count, author distribution, date gaps, landscape vs. portrait photo counts, and low-res / collage flags.
- Based on real data (never guesses), the human Editor-in-Chief locks:
  - Trim size & orientation (e.g., `240 × 180 mm` landscape photo-essay);
  - Typography & locked line-height (e.g., `9pt` body with `1.75×` leading);
  - Editorial voice rules (e.g., preserve each co-author's authentic tone).

## Act III · Structured Weaving (结构化编织)
- Separate **content** (JSON/YAML manuscript + captions + `figure_id` + `focus` + `source_url`) from **presentation** (Typst theme).
- Use 2–3 rotating page layout variants (side-by-side split, top photo strip, wide breathing spread) so long books keep visual rhythm.
- One structured manuscript can power multiple editions (e.g., a complete interactive digital edition with clickable source links + a condensed print-candidate edition).

## Act IV · Human-in-the-Loop Proofing (人机共审)
- **Automated Gates** catch mechanical regressions:
  1. EXIF physical orientation, white-seam collage detection, crop-loss ceiling (`>48%` blocks), effective PPI check.
  2. PDF physical coordinate inspection: text overflow/clipping, embedded fonts, link & bookmark integrity.
  3. Cross-version regression keyed by **stable `figure_id`** (not shifting page numbers).
- **Human Visual Review** focuses purely on taste and truth: reading high-resolution contact sheets and before/after diffs to verify faces, captions, pacing, and narrative resonance.

## Act V · Reproducible Release (交付即仪式)
- Emit a release record with page count, figure count, link count, PPI distribution, and SHA-256 checksum.
- Re-open the final deliverable copy to verify byte-for-byte integrity.
- Explicitly distinguish **screen-verified print candidates** from final CMYK press-proofed files.
