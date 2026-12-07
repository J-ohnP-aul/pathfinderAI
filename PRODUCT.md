# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- Visitors searching for nearby places around Nairobi.
- Registered users who want their interests and travel preferences reflected in recommendations.
- Administrators and system operators maintaining data and external provider configuration.

## Product Purpose

PathfinderAI helps people discover nearby places by location, category, budget, available time, and saved interests. It ranks matching places and shows them on an interactive map. Success means a visitor can submit a useful search and understand the resulting recommendations, including when optional AI or external place services are unavailable.

## Capabilities and Constraints

- Django server-rendered web application with HTML forms and JSON API endpoints.
- Visitors can search by place name, coordinates, or browser location, then filter by budget, time, and category.
- Results include ranked places, a calculated match score, and a map when coordinates are available.
- Registered users can save preferences that affect recommendations.
- Optional AI summaries and external place providers must not replace or block the scored-results fallback.
- No booking, payments, reviews, saved itineraries, or conversational planning flow are implemented.
- Preserve Django routes, forms, validation, CSRF protection, context variables, map behavior, and authentication flows during visual work.

## Brand Commitments

The user requires an architectural, experimental editorial design inspired by the supplied images: black-and-white upward-looking city architecture, monochromatic surfaces, signal red, oversized uppercase type, and geometric red outlines. The implementation must use black `#080808`, off-white `#F2F0EB`, concrete gray `#BDBDBD`, architectural gray `#777777`, and signal red `#E10600`; avoid unrelated colors and generic Neo-Brutalist styling. Preserve readability, accessibility, responsive behavior, and application function.

## Evidence on Hand

- Existing product requirements and current capability descriptions: `docs/SRS.md`.
- Existing discovery, account, and preference templates under `templates/`.
- The user supplied two architectural image references in the conversation. They are references, not confirmed licensed production assets.

## Product Principles

- Make the search inputs and next action easy to identify.
- Show recommendation evidence in a clear, scannable way.
- Treat AI summaries as optional context; scored results remain usable on their own.
- Preserve user control over location and preferences.
- Keep the interface usable on small screens and with keyboard or assistive technology.
