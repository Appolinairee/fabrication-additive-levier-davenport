# Research — Part 1 : locking lever (Davenport Model B)

Deep research carried out 28/12/2026. All downloaded source files are in `sources/`.

## 1. Part identification

Howmet slide names it **« Cam Lever – Locating »**, ≈ 15 cm, function: *mechanical locking of the barrel head after each indexing, guaranteeing precise spindle positioning before machining*.

In the official Davenport nomenclature, two references match:

| Part no. | Official name | Role |
|---|---|---|
| **5080-34-1** | LOCATING LEVER | Main lever arm locking/locating the revolving head |
| **5080-35-1** | CAM LEVER - LOCATING | Extension of the locating lever (« Locating Lever Extension » per install tip) |
| 5080-34-1-SA | LOCATING LEVER ASSEMBLY KIT | Retrofit version with needle bearings (bulletin 624-2-SA, 2018) |

The photographed part (~15 cm, bore, eyelet, window, threaded hole) is **most probably the main lever 5080-34-1** (or the -SA assembly) — not the small extension. Certainty requires the official drawing (Parts List Book, p.5) or the exact part number from Howmet.

### Associated parts (official nomenclature)

| No. | Name | No. | Name |
|---|---|---|---|
| 624-1 | LOCATING LEVER STUD (soft pin Ø.250") | 5080-196 / -RM | LOCATING LEVER ECC BUSHING |
| 624-2-SA | Needle Bearing Stud Assembly | 5080-36 / 5080-37 | LOCATING LEVER ROLL / ROLL PIN |
| 5080-35-1-S | CAM LEVER SCREW | 5080-35-SB / -SS | BUSHING SCREW / SOCKET SCREW 7/16-14 |
| 5080-201 | CAM LEVER SUPPORT BRACKET | 5080-215 | CAM LEVER BLOCK STUD |
| 5080-75-1 | LOCATING & CLAMPING CAM | 729 / 724-1…5 | LEVER BLOCK / LOCATING BLOCKS |
| 8-SA / 8-SA-OS | REVOLVING HEAD (Ø ~8.79") | 9-27 | STATIONARY HEAD |

Part 2 of the project (« support de barillet », ≈ 30 cm) = **MB-380-2 / 5080-380-7 REV HEAD SUPPORT RING**.

## 2. Documented function & specifications

- Locks and locates the **revolving head** after each Geneva indexing (~0.4 s index → ~8,600 cycles/h).
- The 5 locating blocks (724-1…5) must land within **±0.001" (~±0.025 mm)** of each other (tech tip ST-6183 procedure).
- Lever must **clear the blocks during index**, then contact **angle-side first** with **0.012" (~0.3 mm) pushback** when locking (OEM maintenance blog).
- Adjustment: eccentric bushing 5080-196 sets lever position so spindle 3 reads **< +0.002"**.
- Install procedure (TT-5080-34-1, OCR'd from scan): measure mounting opening with planer gauge; blued faces lapped to **90 % bearing**; pin hole **Ø .248" (~6.3 mm)** ~1/2" deep, soft pin **Ø .250"**; threads **1/4-20 × 1/2"** (834-10-8), **7/16-14** bushing screw, **3/8-16** through-tap for eccentric.
- Monthly maintenance: verify lever locks correctly and roll turns; check for twisted front cam shaft.
- Geneva star wheel bulletin 5134-1: bronze bushing wear → inconsistent indexing → **head crashes** (cracked ribs, major teardown); needle bearings last ~10× longer. Same wear family affects the locating lever (bronze bushings → repeated adjustment, pick-up/seizure).

### Machine context

- Davenport Model B: 5-spindle automatic screw machine, patented 1902, still built today (Brinkman Products, Rochester NY). 10 hp, spindle speeds 500–4,500 rpm, cam-driven, ~3,000 lb.
- Used machines: ~10 k$ (1971, partial) to ~37.5 k$ (1996 rebuilt) → head crash = major cost/downtime; locking function is critical.
- **Important**: the part is NOT obsolete — OEM sells the 5080-34-1-SA kit worldwide. The AM argument must be **lead time, unit cost, Morocco logistics**, not unavailability.

## 3. What this gives the project

1. **Functional analysis**: exact function (post-index locking/locating), mating members (cams, rolls, blocks, eccentric), setting tolerances (±0.001", +0.002", 0.012" pushback). The square window in our CAD is probably access/roll space or the 5080-35-1 extension — to confirm on machine.
2. **Reverse engineering**: interfaces identified → measurement table C1–C15 can be pre-filled (pin Ø .248/.250", threads 1/4-20, 7/16-14, 3/8-16, 90 % bearing). Remaining unknowns: bore Ø, centers, window dims, thicknesses, material.
3. **Variants**: OEM's own needle-bearing retrofit (624-2-SA) is a precedent for modernizing this subsystem → variant B can target "OEM-equivalent or better" (e.g., integrated adjustment, lightening, smooth transitions in the locking path).
4. **Economics**: compare OEM price (quote needed) + US shipping/customs vs local AM print. LPBF benchmark ~€3.5–10/cm³; part ≈ 67 cm³ → roughly €500–900/part before machining — to be validated with Moroccan providers.
5. **DFAM**: current shape carries casting-driven bosses/radii; AM frees transitions where cyclic locking loads apply.

## 4. Missing / manual actions

- Dimensioned drawing: Parts List Book Model B p.5 (23 MB scan, vintagemachinery.org — unreachable at download time) or operator manual 1983 (~80–93 USD). Alternatives: ask Davenport portal, Hye-Tech, ISMS for the 5080-34-1 drawing.
- Quotes: ISMS, Hye-Tech, SettersTools (roll/pin only), Davenport distributor.
- On site: physical measurement C1–C15, material ID (magnet/spark/hardness), wear documentation, effort estimate.

## 5. Sources

`research/sources/`:
- `davenport/` — 15 OEM PDFs: 11 tech tips, machine condition checklist, bulletins 624-2-SA & 5134-1, World of Attachments.
- `parts-catalogs/` — full nomenclature (120 p., Turning Concepts) + ISMS catalog page.
- `am-economics/` — GE Additive white papers (LEAP fuel nozzle: −95 % inventory, −30 % cost, 5× life).
- `forums/` — OEM maintenance/head articles + « Davenport Dinosaurs » (machine still in production worldwide).

External references: davenportmachine.com, hyetech.com, internationalscrew.com, setterstools.com, graffpinkert.com, swistek.com, lathes.co.uk, astrela3d.eu, dpsd.ma, 3dware.ma, dssf.fr, medias24.com (Thales 3D Maroc).
