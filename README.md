[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Kikuk00/makefun-u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Kikuk00/makefun-u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

# Studio Product Photo: Fill 5 Slots, Paste, Sell

```
STUDIO PRODUCT PHOTO - fill 5 slots, paste, sell
TEMPLATE: 'Studio e-commerce photo of [PRODUCT+material+colour] on [BACKGROUND: seamless matte-white sweep], [LIGHTING: softbox key 45° left, bounce fill, soft shadow below], [CAMERA: 45° three-quarter, 85mm, f/8, sharp front-to-back], [STYLE: minimalist premium catalogue, true colour, faint reflection], photorealistic 4K, no props/hands/text/watermark'
EXAMPLE: 'Studio e-commerce photo of a matte sage-green steel bottle on a seamless matte-white sweep, softbox key 45° left, bounce fill, soft shadow below, 45° three-quarter, 85mm, f/8, sharp front-to-back, minimalist premium catalogue, true colour, faint reflection, photorealistic 4K, no props/hands/text/watermark'
Swap only bracketed words; settings stay locked.
```

## Why it works

A shop listing does not need a new photographic idea for every product;
it needs the same photograph, repeated reliably, so a grid of items
looks like one catalogue instead of a pile of unrelated renders. This
formula achieves that by splitting the prompt into five labelled slots —
product, background, lighting, camera, and style — and, crucially, by
pre-filling four of them with concrete defaults. The user only has to
describe the item itself, in material-and-colour terms, while the
seamless white sweep, the softbox position, the bounce fill, and the
soft shadow underneath stay identical from shot to shot.

The camera slot does quiet but important work. A three-quarter angle at
85mm with an f/8 aperture reads as a deliberate studio setup: mild
telephoto compression flatters product shapes, and the deep focus keeps
labels and edges sharp from front to back, which is exactly what a
buyer inspecting a thumbnail wants. The style slot protects colour
accuracy and adds just a faint reflection, enough to suggest a premium
surface without turning the background into a mirror. The trailing
negatives — no props, hands, text, or watermark — close off the most
common ways generated product shots become unusable for a real listing.

Showing a worked example beside the template matters as much as the
template itself. A seller can copy the example, replace the bottle with
their own product description, and paste, without first having to
interpret bracket syntax. And the final instruction, to swap only the
bracketed words while the settings stay locked, is the consistency rule
stated plainly: variety belongs in the product, never in the lighting
or camera, so the whole storefront keeps one visual voice even as new
products are added week after week.

## How to run

```sh
python3 main.py
```

The script uses only the Python standard library. It writes the entry
text to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR`,
falling back to `OUTPUT_DIR`, and then to `/output`. To test locally
without touching `/output`:

```sh
OUTPUT_DIR=/tmp/product-photo python3 main.py
cat /tmp/product-photo/entry.txt
```
