# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Personal portfolio website, served by GitHub Pages at https://redwane-stdy.github.io from the `main` branch root.
It is a single plain `index.html`: titles, lists, links and one image (the GitHub avatar). No CSS, no JavaScript,
no build step. Edit `index.html` directly.

## Design (chosen by the owner on 2026-12-12)

No design at all: plain HTML only. The earlier illustrated design (Ethereum Foundation style) was removed on
2026-12-12 at the owner's request. Do not add styles back.

Content comes from the CV project (`../CV`, mainly `CV_Commodities_2pages.tex`): keep "What I do now", skills and
projects in step with it.

Blog: `blog/index.html` lists posts (newest first); each post is a copy of `blog/template.html`.

On 2026-12-12 the owner added their employer (Shift Technology) to the page themselves: that is now allowed.

## Rules (decided by the owner on 2026-12-09)

- **Contact is GitHub and LinkedIn only.** Never add an email address, phone number, location, employer name,
  crypto wallet addresses or any other personal information.
- Content is in English.
- Every number shown on the page must match the README of the linked repository.
- Commits use the GitHub noreply address `220197649+Redwane-stdy@users.noreply.github.com`.

## History

The old Go version (with an email address and wallet addresses) was removed from the public history on
2026-12-09. A local-only copy is kept in the branch `old-site-backup`; never push that branch.

`design.md` and the `website` binary are leftovers from the old version and are not published.
