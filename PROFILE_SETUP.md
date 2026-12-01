# Profile maintenance

The visible structure is **credential → introduction → recognition → practice
areas → stack → GitHub activity → background → contact**. It intentionally has
no featured-project list. The Stellar Elite poster is tucked into a collapsed
detail beneath the recognition table, so it does not dominate the profile.

## Evidence and wording

- The Rally Latinoamericano de Innovación certificate records **third place
  in the Innovation category for team a52 at the UMSA venue in Bolivia**. It
  does **not** establish a region-wide third-place result.
- A separate certificate records participation on **16–17 October 2026**;
  the certificates were issued **20 October 2026**.
- The Stellar Elite visual describes TilcAI and the closing of the BAF ×
  Stellar program. It is presented as cohort participation, not a prize.
- The certificates remain in Omar's private source folder and are not copied
  into this public repository. If public verification is later desired, first
  review their QR codes and personal information.

## Dynamic assets

- `profile.json` supplies the credential text and fallback GitHub numbers.
  `scripts/render_profile.py` produces four credential SVGs for desktop and mobile
  in both themes, plus the divider. `update-profile.yml` runs daily and when the
  config, Python renderer, or portrait changes.
- `assets/portrait-dots.webp` comes from Omar's Dots fino portrait project.
  A 120 × 150 crop of the original color grid frames the head and shoulders.
  It is rendered at 480 × 600 with a fine dot texture that fades over the face.
  Each SVG embeds the WebP for display in the README.
- `scripts/credential.py` defines the layouts and colors.
  `scripts/credential_art.py` sweeps a narrow highlight across the portrait
  with a subtle offset in the dot texture. The same loop animates the fine OQV
  particles. Reduced motion shows the intact portrait and monogram.
- `profile-3d.yml` generates the contribution graphic for dark/light themes.
- Both workflows use the built-in `GITHUB_TOKEN`; no personal token is needed.

Run `python scripts/render_profile.py --offline --output-dir ../oqv-preview`
to check layouts with fallback metrics in a separate folder. Run
`python scripts/render_profile.py` to refresh the published files.

## GitHub account settings

The sidebar bio and pinned repositories are controlled in GitHub account
settings, outside this README. The README itself does not list projects.
## Agentes IA + Blockchain (29 October 2026)

- The [public Luma event page](https://luma.com/742fo5f8) lists Omar as a host and credits Crypto Coders and ADC as organizers, with BAF and Stellar as supporters.
- The private event report records 277 approved registrations and 121 check-ins (43.7% of approved registrations). It does not prove subsequent Stellar ambassador conversions.
- Keep the report private: it includes a personal identifier and financial details. Publish only the aggregate summary in the event record.

## Event history and credential art

- [Event index](docs/EVENTS.md) keeps dated activities from newest to oldest by year. Entries without exact dates stay in the separate year-only list.
- The November 15 jury role is specific to the Cochabamba edition. The event page verifies its dates and venue. Omar’s personal credential records his role.
- `assets/space-apps-cochabamba-jury.svg` is an illustrated portfolio recreation. The original photo with its QR stays private.
- Interactive flipping and scroll effects live in [OMIDEV](https://omidev.vercel.app/#events). GitHub presents a static badge and links to the event record.
