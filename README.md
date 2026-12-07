# wyldwood-pins

Public image hosting for Wyldwood Grove Pinterest pins (GitHub Pages).
The URLs go into the **Media URL** column of the master pin sheet and the Pinterest bulk-create CSV.

## URL pattern

```
https://patricia-digital-studio.github.io/wyldwood-pins/<YYYY-MM>/<file>.png
```

Test: https://patricia-digital-studio.github.io/wyldwood-pins/test-pin.png

## Rules

- One folder per batch month, named by the month the pins **go live**: `2027-01/`, `2027-02/` …
- File names: lowercase, hyphens, no spaces or umlauts: `<product>-<angle>-<nn>.png`
  - e.g. `compendium-grimoire-01.png`, `astro-calendar-plan-2027-02.png`, `woty-botanical-imbolc-01.png`, `blog-yule-tired-witches-01.png`
- 1000 × 1500 px, PNG or JPG, under 2 MB.
- Never rename or delete a file until its pin is live: Pinterest pulls the image from this URL, and a broken link fails the pin.
- Old months can be cleared out once all their pins are live (Pinterest keeps its own copy).
- `.nojekyll` stays in the root so GitHub Pages serves files as-is.

## Batch workflow

1. **Master** = Claude Sheet "Pinterest Pin Schedule Dec 2026", tab `Master` (https://claude.ai/artifact/Teiod6oAYybAjoVGueAjv1). Every pin lives there, old and new, with tracking columns (Pin URL, Impressions, Saves, Outbound clicks, Last checked).
2. New pins are added as rows with Status **Draft**. Image file = the file name in this repo (with `.png`); Media URL fills itself from Publish date + Image file.
3. Images are pushed to `<YYYY-MM>/` here. When a row is complete and its image is live, Status → **Ready**.
4. Export: read the Master rows to JSON, run `python3 -I scripts/export_csv.py rows.json pinterest-YYYY-MM-DD.csv`. Only **Ready** rows go in. Publish time defaults to 18:00 UTC (`--time HH:MM` to change).
5. Upload the CSV in Pinterest: Settings → Bulk create Pins. Then Status → **Scheduled**.
