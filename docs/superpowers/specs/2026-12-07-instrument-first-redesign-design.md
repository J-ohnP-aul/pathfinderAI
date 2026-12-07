# PathfinderAI instrument-first architectural redesign

## Intent

Give PathfinderAI a distinctive architectural editorial identity while keeping discovery—the location and trip-constraint form—the first and clearest task. The visual language follows the user's supplied reference: monochrome upward-looking architecture, concrete texture, signal-red fields and outlines, condensed uppercase display type, and small monospaced metadata.

## Users and purpose

Visitors search nearby places around Nairobi. Registered users can save interests and travel preferences that shape recommendations. The redesign should make the first search easy to begin, results easy to compare, and account/preferences tasks easy to complete.

## Goals

- Put the discovery form and its primary action in the first visual hierarchy.
- Use suitable architectural imagery as a supporting visual, with grayscale treatment and selective red geometry.
- Carry one black/off-white/concrete/red system through home/search, map and results, preferences, login, and registration.
- Keep long labels, validation errors, location status, AI status, results, and the map legible and responsive.
- Retain the existing content and functionality without inventing product capabilities or claims.

## Non-goals and anti-goals

- No change to recommendation rules, place providers, authentication, endpoints, or data model.
- No booking, saved-trip, review, or assistant features.
- No generic centered SaaS hero, colorful stock photography, arbitrary accent colors, decorative controls, or illegible overlapping text.
- Do not use the reference poster's exact composition or copy its artwork.

## Approaches considered

1. **Editorial discovery spread:** image and large type share the opening with the form; recommendation content follows. This gives the art and task equal weight but risks making the search feel secondary.
2. **Instrument-first composition (selected by the user):** the search form is the largest and earliest functional element; architectural imagery, oversized red typography, and hard-edged outlines frame the form and lead into map/results. Account and preference forms use the same visual system in denser, calmer layouts. This keeps the requested art direction while supporting the product's primary job.

## Constraints and preserved behavior

- Existing stack is Django templates, CSS, and vanilla JavaScript; no framework or build pipeline is introduced.
- Preserve route names, form field names and IDs, CSRF tokens, accessibility labels, context variables, Leaflet map setup, geolocation/manual coordinate flows, validation and error presentation, and authenticated navigation.
- Use the specified palette exactly as the visual system. Apply reduced-motion support to any new motion.
- User-provided reference images are not treated as production assets unless their files are available and appropriate to reuse; use suitable existing local assets if present, otherwise identify an image asset needed for the intended composition.

## Implementation scope

Redesign the shared shell and global CSS, then adapt the discovery, preferences, login, and registration templates. Keep editorial typography and geometric treatments subordinate to form clarity, mobile layout, keyboard operation, contrast, and visible focus. Review the rendered screens at desktop and mobile sizes before calling the redesign complete.

## Builder calls

- Use the instrument-first layout across the existing web application.
- Let home/search and results carry the strongest architectural image treatment; keep authentication and preferences more compact while retaining the same identity.
- Keep existing user-facing facts and product copy unless a small wording adjustment is required for a label or accessibility.
