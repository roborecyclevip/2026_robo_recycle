# S5 gantry clamp

[Carriage measurements and design videos](../docs/mechanical/carriage/README.md) · [Mechanical guide](../docs/mechanical/README.md)

Open these STL files directly in your slicer. No Python or CAD setup needed.

![Assembled and exploded clamp: upper cap, centre body, and replacement upper motor support](assembly_diagram.png)

## Print order

1. Print the three `check_*.stl` files first. Check the nuts and both bearings against your actual parts.
2. Once they fit, print one each: `centre_body.stl`, `upper_cap.stl` and `motor_support.stl`. Keep your existing lower motor holder. Review supports in the slicer, especially the centre body's downward-facing bearing seat and the screw recesses. Do not mix these with the earlier motor-feet design.

## Hardware

- 8 × M3×15 mm round-head bolts for the bearing caps.
- 8 × ordinary M3 hex nuts (5.5 mm across flats, about 2.4 mm thick). Not nyloc or flange nuts.
- 8 × M3 flat washers (7 mm outside diameter, 0.3–0.8 mm thick).
- Your four existing outer black screws, only if they have suitable engagement through the new 4 mm flange. Their thread size is unconfirmed. The earlier M3×20 motor bolts are no longer needed.

Bunnings packs: [M3×15 bolts and nuts](https://www.bunnings.com.au/pinnacle-m3-x-15mm-zinc-plated-round-head-bolts-and-nuts-20-pack_p0168388), [washers](https://www.bunnings.com.au/pinnacle-m3-black-flat-washer-12-pack_p0257725). One pack of each covers the clamp hardware. Check Campbelltown stock before going.

## Assembly and fit

The new upper motor support is **105 × 43 × 20 mm**, with ribs on both sides. Its four outer mounting locations are solid: transfer their positions from your existing piece and drill only after checking fit. The joining flange is flat and 4 mm thick, an assumption to check against the retained motor holder. Do not drill through ribs or the central clamp/nut pockets.

Slide the eight nuts into the centre body's side slots. Four M3×15 bolts attach the upper cap from above; four attach the motor support from underneath through its recessed holes. Use a washer under each head. Adjust both bearings independently before attaching the support to the retained motor holder using the four outer screws. The clamp screws must not pass through the existing holder or span both bearings.

**Prototype: fit and drill-load strength are untested.** Bearing spacing is 18 mm; lower rod axis is 15 mm above the joining face, assumed centred across the support. Bearing seats fit the measured 17.44 mm and 13.14 mm sleeves, not the moving rods. Keep the small clamp gaps; do not force faces shut. Check tool height, wiring, belts, frame and full travel after moving endstops. Stop if bolts bottom out, plastic cracks or rods bind. Do not force a fit or use for unattended drilling.
