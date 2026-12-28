---
name: hardware-workshop
description: Create or refresh an interactive hardware assembly workshop from a parametric CAD project, especially OpenSCAD. Use for exploded parts viewers, numbered illustrated assembly guides, revision review, BOMs and downloadable print kits.
---

# Hardware Workshop

Follow the requested scope. For a complete workshop use the workflow below. For a partial update retain the existing layout, numbering and unrelated outputs. This skill supplies instructions. Inspect available tools before assuming any generator or command exists.

## Establish a reproducible build

- Inspect project instructions, CAD entry points, configurations, exports, existing numbering, guide, build scripts and tests. Identify the target revision and variants. Preserve the live release while staging changes.
- Reuse the project's generator or shared engine with its exact version pin. If absent, create a project-local repeatable build when requested to build the workshop. Record dependencies, versions and one clean rebuild command. Keep source data separate from generated pages. No hardcoded machine paths.
- Start with OpenSCAD. Inspect the actual selectors and modules before scripting exports. Render one printable definition at a time and separately obtain assembled placements from CAD. Compare a reconstructed assembly with the full render. For other CAD systems document an adapter producing equivalent data. Loose STLs alone cannot establish assembly positions.

## Use one versioned project manifest

Adapt existing schemas. Document units, axes, transform order and schema version. Example records in millimeters, with column vectors and transforms from part-local coordinates:

    part: {id: cap, number: "06", name: Bearing cap, kind: printed, mesh: meshes/cap.stl, printTransform: identity, kit: frame}
    instance: {id: cap-left, part: cap, assemblyTransform: [1,0,0,-30, 0,1,0,0, 0,0,1,0, 0,0,0,1], explode: [-20,0,0]}
    step: {id: seat-left, uses: [cap-left], dependsOn: [], text: Dry-fit the left cap., review: draft}

Use row-major matrix storage for this example. Apply explosion as an assembly-space offset scaled by the slider. Apply print orientation independently to the local mesh. If assembled meshes already contain placement, use identity to avoid double transforms.

- Keep stable IDs and display numbers across revisions, including leading zeros. Avoid recycling retired numbers. Repeated instances share a part number. Derive installed quantities per variant from instances, listing spares separately.
- Track purchased and cut items, exact specifications, material, fastening method, tools, verified supplier links and unresolved choices. Distinguish reference geometry from BOM items. Never infer glue, tolerances or fastener lengths solely from visual proximity.

## Generate the workshop

- Use a shared layout with project branding. Provide orbit, zoom, reset, assembly groups, explode slider, visible numbered callouts with leader lines, synchronized searchable parts list, selection, isolate and restore. Keep labels legible on mobile by decluttering and prioritizing selection. Distinguish hardware with color and a text legend.
- Drive the walkthrough and illustrated PDF from the same step records. Show prerequisite parts in context, highlight additions and hardware, choose a clear camera angle and give quantities, tools, orientation, attachment method and a physical check. Separate dry-fit from permanent attachment. Offer previous/next and direct step links. Keep project-specific interactive demos optional.
- Generate the BOM, individual print-oriented STLs, grouped ZIP kits with quantities, and revision-marked guide from the same selected variant. Bundle assets locally. Provide a local preview server and portable offline export. Test offline opening independently of the development server. Use relative links and embed assets where local file restrictions require it.

## Review revisions and verify

Draft instructions for human review before publication. Preserve approved text and manual edits. Compare geometry, placements, hardware, step dependencies and source hashes against the last approved snapshot. Trace changes through mates, clearance, tool access and subsequent steps. Show a concise diff with reasons for review. If dependencies are uncertain flag the affected assembly. Regenerate affected outputs and retain unaffected approvals. Keep drafts clearly marked until reviewed.

Rebuild in staging. Check unique IDs and display numbers, resolved references, variant quantities, actual archive contents, stale files and links. Compare a numbered part across the viewer, PDF, BOM and print kit. Exercise selection, explosion endpoints, step navigation, offline downloads and narrow screens. Inspect rendered PDF pages for clipping and missing labels. Report what passed, what remains unverified, review items, artifact links and the rebuild command. Distinguish digital checks from physical validation.
