# Accessibility Checklist: UmoyaTrack

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Monday 16 November 2026 (Day 5) |
| Target | WCAG 2.1 level AA (the brief asks for accessible, mobile-friendly screens; AA is the usual standard) |
| Method | Automated script run on the 14 prototype pages at 1280 px and 360 px (`a11y_results.json`) plus colour contrast calculated from the CSS colours. This is not a full audit with a screen reader. |

## 1. Automated results (28 page checks)

| Check | Result |
|---|---|
| Exactly one `h1`, `lang="en"`, a page title and one `main` on each page | Pass on all 14 pages |
| Every input, select and textarea has a label | Pass: 0 unlabelled controls |
| Buttons, links styled as buttons and fields at least 44 px high | Pass: 0 smaller controls |
| No horizontal scroll at 360 px | Pass after one fix (see section 4) |

## 2. Colour contrast (calculated)

| Pair | Ratio | Needed | Result |
|---|---|---|---|
| Body text on page background | 14.43:1 | 4.5:1 | Pass |
| Muted text on white | 7.56:1 | 4.5:1 | Pass |
| White on primary buttons and header | 8.66:1 | 4.5:1 | Pass |
| White on dark navigation | 11.75:1 | 4.5:1 | Pass |
| Error text on white | 7.19:1 | 4.5:1 | Pass |
| Success text on white | 7.48:1 | 4.5:1 | Pass |
| Input border on white | 3.55:1 | 3:1 | Pass |
| Focus ring on white | 6.39:1 | 3:1 | Pass |
| Status badges (text on badge background) | 7.59:1 to 10.48:1 | 4.5:1 | Pass |

## 3. Checklist against WCAG 2.1 AA

| Criterion | How it is met | Evidence |
|---|---|---|
| 1.1.1 Non-text content | No informative images; bars are decorative (`aria-hidden`) with a table of the same figures | `09_report_status.html` |
| 1.3.1 Info and relationships | Labels tied to inputs; fieldsets and legends for radio groups; table headers with `scope`; captions | all form pages |
| 1.3.4 Orientation / 1.4.10 Reflow | Layout works from 360 px with no sideways scroll | `a11y_results.json` |
| 1.4.1 Use of colour | Status always shown as text as well as colour; errors have the word "Error" | status badges, 02b |
| 1.4.3 Contrast (minimum) | See section 2 | calculated |
| 1.4.4 Resize text | Sizes in rem/em; layout holds at 200% zoom (to confirm in a manual test) | `style.css` |
| 1.4.11 Non-text contrast | Borders and focus ring above 3:1 | section 2 |
| 2.1.1 Keyboard | All controls are native HTML elements | prototype |
| 2.4.1 Bypass blocks | "Skip to main content" link at the top of every page | all pages |
| 2.4.2 Page titled | Each page has a unique title | checks |
| 2.4.3 Focus order | Follows the visual order; no positive `tabindex` | markup |
| 2.4.6 Headings and labels | One `h1`, then `h2`; descriptive labels | markup |
| 2.4.7 Focus visible | 3 px focus outline in the stylesheet | `style.css` |
| 2.5.5 Target size (AAA, used as a guide) | 44 px minimum, 48 px designed | checks |
| 3.1.1 Language of page | `lang="en"` | checks |
| 3.2.3 / 3.2.4 Consistent navigation and identification | Same header, menu and button styles on every page | prototype |
| 3.3.1 Error identification | Error summary with links, text next to each field, `aria-invalid` | `02b_capture_errors.html` |
| 3.3.2 Labels or instructions | Required marks, hints and examples | forms |
| 3.3.3 Error suggestion | Messages say how to fix the problem | 02b |
| 4.1.2 Name, role, value | Native controls; `aria-current` on the active menu item; `aria-live` on the fee box and tracking result | markup |
| `prefers-reduced-motion` | No animation when the user asks for less motion | `style.css` |

## 4. Problems found and fixed

| Problem | Where | Fix |
|---|---|---|
| Page was 1 px wider than a 360 px phone and the bar chart counts were cut off | Status summary on phone | Bars stack under the label on narrow screens; table totals reflowed (`style.css`) |

## 5. Not yet tested (to be done on the working application)

- A real screen reader pass (NVDA on Windows, TalkBack on Android).
- Zoom to 200% and keyboard-only use on the real forms.
- Testing on an actual Android phone.

These are listed in the Day 8 test plan.
