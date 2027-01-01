# Drawing Library dependency audit v1.0

This is the procedure and ownership map, not a claim that a full dependency scan has passed.

- Run `python3 "docs/Audit Dependencies v1.py" --json /tmp/library-dependencies.json` from a full checkout (use an appropriate temporary path on Windows). The script inventories references without rewriting source.
- Canonical SVGs: `docs/Drawings/`, `docs/Feedback/`. Public artwork mirrors: `docs/Artwork/`. See [organized folders](../../docs/Organized%20Folders%20v1.md).
- Build the staged site using `python3 "docs/Build Library Site.py" --output _library-stage`. Use `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py` for targeted staging diagnostics, not independent source edits.
- Native Triangle artifacts in `docs/Triangles/` are qualified in ICC-System. The public Gallery copy is built by `docs/Build Triangle Gallery.py`, which checks receipt and artifact hashes before adding `docs/Triangle Gallery Presentation.css`. Presentation CSS is independently maintained; structural template or renderer changes require qualification.
- The standalone Triangles and Drawing Library publish via Personal-Tools GitHub Pages. Study Guide ChatGPT Sites publication is separate.
- Preserve public URLs, catalogue IDs, browser storage and rollback evidence. Check actual staged and live assets, not merely the documentation or a successful merge.

See [Library README](../../docs/README.md), [release instructions](../../Infrastructure/Visual%20Operations/CLAUDE%20Release.md), and [Library authority](../../docs/AGENTS.md). Record actual audit output and exact source revision when executing an audit.
