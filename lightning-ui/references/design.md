# Lightning Console design guide

Use the rendered references for proportions and the CSS for exact values. These screenshots show the bundled sample application with synthetic telemetry.

| Theme | Desktop | Phone |
|---|---|---|
| Graphite | [1440 px](screenshots/dark-1440.png) | [390 px](screenshots/dark-390.png) |
| Warm paper | [1440 px](screenshots/light-1440.png) | [390 px](screenshots/light-390.png) |

## Visual grammar

- Use the local Host Grotesk 400, 500 and 600 for labels, prose, headings and navigation. Headings use medium weight and tight tracking. Use Atkinson Hyperlegible Mono 400 and 500 for numerical readouts, timestamps and identifiers. Align columns with tabular numerals. Preserve units and use consistent precision per measure.
- Start in graphite. Use paper for the page, paper-2 for raised surfaces, paper-3 for recessed controls, ink for essential text and muted for supporting information. Use the tokens in ../assets/lightning/tokens.css. The final overrides in ui.css and app.css matter. Check both themes before adding colors.
- Use amber for a primary action, focus or selected sample. Cool blue is the main data series. Preserve method colors across views. Reserve green and red for meaningful states, always with a text label or marker. Keep media exposure independent of UI theme.
- Space related controls 8–12 px apart, groups 16–24 px apart. Base controls are 40 px high with 6 px corners. Panels use a 1 px rule, 10 px radius and no shadow. The application shell caps at 1560 px with a 32 px desktop gutter. Use the included responsive rules. Avoid decorative gradients, glowing edges and oversized introductory copy.

## Compose for the task

Use html[data-ui=console], header.container, .topbar, a.wordmark, nav.site-links with aria-current, and the theme button. Start main.container.console-body with a short .page-heading, scope and one useful action. Keep meaningful data visible above the fold.

- **Overview** — Add .overview-page. Use .cards with four .card children, small labels and .value numbers for a divided strip. Put dense comparisons in a .tablewrap with horizontal scrolling. Preserve row identity and filters. Show denominators, failures and provenance near results.
- **Inspection** — Use .layout with .box panels for the primary plot or media and secondary details. Synchronize the selection across charts, table and detail pane. Offer keyboard-accessible previous/next and a scrubber. Label axes and units. For canvas charts redraw on themechange and resize. Support gaps, hover and keyboard inspection.
- **Application** — Use .field with associated labels, native controls, a compact toolbar, and a visible saved/dirty state when editing. Keep destructive actions separate from the primary task. Prefer inline validation and repair guidance.
- **Long-running work** — Distinguish finished, failed, waiting, paused and running. Separate overall completion from current-stage work. Use measured time and actual totals. When no ETA is defensible show the current operation or blocker. Never convert unknowns into zero.

On narrow screens wrap navigation, use two summary columns, stack the detail pane below the main view, and constrain table scrolling to its wrapper. Ensure visible focus, accessible names, an explicit current state and a text equivalent for chart values.

## Portability

The CSS and theme script were extracted from Lightning viewers/sequence_review. Absolute font and CSS imports were made relative. Keep source metadata and OFL notices with the WOFF2 files. The starter runs locally with no CDN, service or build step. Use the host's own routing, chart library and data access. Avoid shipping unused application-specific styles when integrating a subset.
