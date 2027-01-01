# Original-document intake and archive policy

Original PDFs, source ZIPs, design files, screenshots, architecture notes, research outputs, feature plans and specifications enter the Library through a documented intake.

For each item record a stable document ID, original filename, source repository/location, source ref/commit/blob when available, SHA-256 when bytes are accessible, received date, owner/source, type, authority level, project area, status, supersedes/superseded-by relation, access restrictions, and links to derived documents.

Never assume a document's contents from its filename. Inspect parsed text and page images when needed. Record extraction limitations. Preserve the exact original bytes; normalized Markdown is a derivative. Resolve duplicate-looking documents by content hash and provenance, not title.

Large binary documents may use Git LFS after reviewing quota/retention implications. Generated APKs and build artifacts do not belong in the original-document Library.
