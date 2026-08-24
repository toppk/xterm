# Importing xterm upstream history

This repository treats xterm's published patch series as a real upstream, not
as vendored source.  The `xterm-upstream` branch contains only pristine xterm
source, with one commit per published patch level.  Development belongs on
`master` (or topic branches) and can be rebased onto the updated upstream branch.

The available patch files begin at patch 201, but they are deltas and the
archive has no matching xterm-200 base tarball.  This is a maintainable upstream
line, not a history-recovery project, so it starts at the first full snapshot,
xterm-223, and uses every patch from 224 onward.  Patch 223 supplies the
original author and date metadata for the root commit.

## Initial import

From the project directory, run:

```sh
tools/import-xterm-history
```

If necessary, the script initializes that directory as a Git repository.
It requires Bash, Git, curl, GNU patch/date/tar, Pandoc, and iconv.

The command does not check out another branch or modify working-tree files.  It
creates or fast-forwards `xterm-upstream`, and creates lightweight tags named
`upstream/xterm-223`, `upstream/xterm-224`, and so on.  Downloads are cached in
the ignored `upstream/` directory.  Each delta is applied in order, then its
tree is reconciled to the corresponding full release tarball so every tag is
exactly the published snapshot, including executable bits, binary files,
generated inventories, and occasional packaging-time corrections omitted from
the traditional diff. Patch and tarball SHA-256 digests are recorded in each
commit.

Commit subjects and bodies are converted to plain ASCII from the matching
patch section in that release's `xterm.log.html`. Artifact provenance follows
the change-log text as Git trailers.

`MANIFEST` hunks are deliberately excluded from patch application because that
generated inventory sometimes describes the patch author's build tree rather
than the preceding published tarball. The canonical file always comes from the
new release tarball.

After the first import, base the development branch on its tip.  If `master` has
no work worth retaining yet:

```sh
git switch -C master xterm-upstream
```

Then restore or commit this importer on `master`.  It intentionally does not
belong to the pristine `xterm-upstream` branch.

## Updating for a new upstream patch

Run the importer again, then rebase the development line:

```sh
tools/import-xterm-history
git switch master
git rebase xterm-upstream
```

For invasive work, keep cohesive changes as separate topic branches where
practical.  That makes it possible to rebase, temporarily drop a surgery, or
format a patch series for upstream independently.

The first development commit moves upstream's flat release tree into the
organized `src/`, `data/`, `docs/`, and `tests/` directories.  Keeping that
move separate and content-identical lets Git's rename detection carry later
upstream edits across the layout boundary during a rebase.  The Meson port and
removal of the old build machinery are separate commits for the same reason.

Useful importer options:

- `--to 410` stops at a particular patch level, which is useful for testing.
- `--offline` uses only the existing cache, including its saved index page.

`XTERM_ARCHIVE_URL` and `XTERM_PATCH_URL` can override the two archive roots,
for example to test against a local mirror.

The generated commit IDs are deterministic for a given Git object format and
set of upstream bytes.  Commit metadata comes from the patches, and each commit
records the SHA-256 digest and source URL of the artifact that produced it.
