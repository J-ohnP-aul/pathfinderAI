---
name: PathfinderAI
description: Architectural day-trip discovery for Nairobi
colors:
  primary: "#E10600"
  primary-deep: "#b90b07"
  neutral-ink: "#080808"
  neutral-paper: "#F2F0EB"
  neutral-concrete: "#BDBDBD"
  neutral-gray: "#777777"
typography:
  display:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "clamp(3.2rem, 5.3vw, 5.4rem)"
    fontWeight: 700
    lineHeight: 0.96
    letterSpacing: "-0.025em"
  button:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "19px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.04em"
  body:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "0.075em"
  mono:
    fontFamily: "IBM Plex Mono, Courier New, monospace"
    fontSize: "0.73rem"
    fontWeight: 400
    lineHeight: 1.45
rounded:
  square: "0px"
spacing:
  gutter: "clamp(20px, 4vw, 64px)"
  xs: "8px"
  sm: "14px"
  md: "22px"
  lg: "34px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral-paper}"
    typography: "{typography.button}"
    rounded: "{rounded.square}"
    padding: "10px 17px"
    height: "46px"
  button-primary-hover:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.neutral-paper}"
  button-secondary:
    backgroundColor: "{colors.neutral-paper}"
    textColor: "{colors.neutral-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.square}"
    padding: "10px 17px"
    height: "46px"
  input-default:
    backgroundColor: "{colors.neutral-paper}"
    textColor: "{colors.neutral-ink}"
    rounded: "{rounded.square}"
    padding: "10px 13px"
    height: "48px"
  navigation-primary:
    backgroundColor: "{colors.neutral-ink}"
    textColor: "{colors.neutral-paper}"
    height: "72px"
    padding: "10px 16px"
  recommendation-row:
    backgroundColor: "{colors.neutral-ink}"
    textColor: "{colors.neutral-paper}"
    padding: "18px 4px"
---

# Design System: PathfinderAI

## Overview

**Creative North Star: "The Redline Field Instrument"**

PathfinderAI pairs the clarity of a working discovery tool with the tension of an architectural print. The search stays first: heavy condensed type establishes the task, then a monochrome city image and sharp red geometry create a distinctive frame around the controls. Results use quiet rows so that place names, match reasons, and measured details remain easy to compare.

The system carries the same visual language into account and preference forms, where photography supports the page without competing with the work. Red marks action, selection, and key editorial emphasis. All navigation, forms, maps, status messages, and result content remain conventional and readable.

**Key Characteristics:**
- Signal red used for primary actions, focus, and selected emphasis.
- Architectural photography treated in monochrome with selective red geometry.
- Condensed uppercase display type paired with a calm sans-serif and measurement mono.
- Square controls, visible borders, and flat surfaces.

## Colors

A compact black, paper, concrete, gray, and signal-red palette carries the entire interface.

### Primary
- **Signal Red**: Primary actions, active navigation, focus, and the typographic emphasis that anchors each screen.
- **Deep Red**: A darker interaction state for primary actions.

### Neutral
- **Black**: Main text, navigation shell, and results ground.
- **Paper**: Page ground, input surfaces, and inverse text on dark grounds.
- **Concrete**: Quiet measured details on dark results surfaces and image fallback grounds.
- **Architectural Gray**: Secondary metadata and subtle navigation text.

**The Red Has a Job Rule.** Reserve signal red for actions, focus, active states, and a few large editorial marks; keep long reading copy black or paper.

## Typography

**Display Font:** Barlow Condensed (with Arial Narrow, sans-serif fallback)
**Body Font:** DM Sans (with Arial, sans-serif fallback)
**Label/Mono Font:** IBM Plex Mono for small technical labels and measured data.

**Character:** Condensed, uppercase display lettering gives the interface its poster-like force. DM Sans keeps instructions and form content familiar; IBM Plex Mono separates location and measurement metadata.

### Hierarchy
- **Display** (700, responsive 3.2rem to 5.4rem, 0.96 line-height): Primary discovery and account headings.
- **Section heading** (700, responsive 2.8rem to 5.4rem): Results and major section titles.
- **Body** (400, 16px, 1.55 line-height): Instructions, descriptions, and recommendation rationale.
- **Label** (700, 0.75rem, uppercase): Form labels and short navigation metadata.
- **Mono** (400, 0.73rem): Eyebrows, counts, coordinates, and measurements.

## Layout

The desktop discovery screen uses an asymmetrical two-column composition: the architectural plate occupies the smaller left rail, and the search instrument takes the wider right area. At tablet widths the form remains usable beside the image; below 760px the search content comes first and the image follows. Use a 1440px maximum content width and fluid page gutters. Account pages keep forms and image plates side by side on desktop and stack on mobile. Results use full-width, separated rows on a dark ground.

**The Instrument First Rule.** Keep the primary form and its submit action in the first visual hierarchy; images and typography frame the task.

## Elevation & Depth

The system is flat. Full borders, tonal ground changes, and the photographic crop establish separation. A small shadow is reserved for map markers where it helps distinguish the labels from map tiles.

## Shapes

Buttons, fields, image plates, and form groups use square corners and hard borders. The architectural image may use a diagonal polygon crop; controls remain rectangular so their function is instantly recognizable.

## Components

- **Primary button:** Signal-red, rectangular, bold uppercase label; darken on hover and lift by two pixels.
- **Secondary button:** Transparent paper-ground control with a black outline; invert to black on hover.
- **Text field and select:** 48px minimum height, paper surface, square 1px border, red focus outline.
- **Navigation:** Black top rail, left-aligned wordmark, right-aligned account links, red filled login action.
- **Recommendation row:** Rank, place name and rationale, measured place details, and a right-side match score; switch to a stacked score on mobile.
- **Architectural plate:** Grayscale upward-looking city photography, a fine red outline, and a restrained red geometric overlay.

## Do's and Don'ts

- Do keep the location, budget, available time, and category controls visible and clearly labeled.
- Do preserve the existing map, location permission feedback, validation messages, and ranked-result content.
- Do use signal red consistently for the main action, keyboard focus, active states, and short emphasis.
- Do let result rows and account forms breathe against the page ground.
- Don't put display text over form controls or obscure important image content with decorative geometry.
- Don't add colors outside the black, paper, concrete, gray, and red family.
- Don't round controls, add soft card shadows, or turn operational screens into posters.
