---
name: lightning-ui
description: Build or restyle web apps, research viewers, dashboards and internal tools in the Lightning Console visual style. Use when the user asks for Lightning UI, Lightning viewer styling, or the bundled Host Grotesk and Atkinson Mono design system. Independent of the Lightning repository and backend.
---

# Lightning UI

Treat the user's application as the product. Reuse Lightning's visual system while keeping the application's terminology, routes, capabilities, authentication, data and branding. Never assume a robotics backend or copy Lightning experiment data.

## Start from the actual design

Resolve paths relative to this SKILL.md. Read [the design guide](references/design.md) and inspect the appropriate bundled reference screenshot for the target viewport. Use [the working starter](assets/index.html) for markup, component hierarchy and interaction patterns.

- For a new standalone application run `python3 scripts/scaffold.py DESTINATION` from this skill directory. The output includes a working three-view example. Replace Relay, its demo data, navigation and actions with the requested content. Remove any unused demo screens.
- For an existing app run `python3 scripts/scaffold.py DESTINATION --assets-only` to install a portable lightning/ directory. The helper refuses overwrites. If the project already has the assets, review differences and reuse them. Match its framework and build pipeline.
- For a full-page implementation load lightning/theme.js in the head before lightning/app.css, followed by lightning/catalogue.css for tables and summaries. Use relative URLs or the framework's asset resolver. Keep the fonts directory with its licenses. For a partial restyle, import fonts.css and tokens.css, scope component rules to the target area and retain the host theme lifecycle. The full CSS contains global selectors.
- For React, Vue or similar, translate the semantic markup to native components. If the toggle mounts after DOMContentLoaded, bind it through the framework and synchronize data-theme on html, storage and accessibility labels. Avoid duplicate theme handlers.

## Validate the result

Run the host checks. For an untouched example use `python3 scripts/verify.py DESTINATION` with Python Playwright and Chromium. Optional flags are `--chromium PATH` and `--screenshots DIRECTORY`. Adapt the checks to real controls once the product changes. Exercise dark and light themes at 1440 and 390 px, keyboard focus, long labels, missing data and small-screen scrolling. Confirm both real fonts load, including after a hard refresh. Check computed styles and screenshots against the bundled references. Report any untested states or intentional deviations.
