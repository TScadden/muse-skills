---
name: blender-modeling
description: Model stylized game assets and characters in Blender (headless, via bpy scripts) the professional way — reference-driven, proportion-first, structurally built — instead of assembling primitives. Covers the full pipeline: reference planes and proportion landmarks, blockout, subdivision cage modeling with edge/support loops, sculpt passes, cloth-simulated garments sewn from pattern panels and draped (never sculpted), Geometry Nodes assists (scatter, garlands, snow caps), vertex-colour zones, game-engine export (FBX for Roblox MeshParts), and hard render QC gates (silhouette test with a numeric IoU score against the reference, multi-angle check renders, reference side-by-side, blocks test). Use when asked to model, remodel, or build 3D assets/characters/props in Blender, to create or fix FBX/OBJ/GLB game assets, or when a generated model "looks like blocks" or "looks blobby". Includes the failure-mode table for primitive-silhouette and unstructured-subdivision models and how to fix each.
---

# blender-modeling

Goal: an asset that **survives the owner's eyes** — it reads as the
reference, at final scale, in a flat render, before anyone is told what
it is.

> Study notes behind this skill: `~/workspace/research_notes/blender-modeling-study-20261102/`
> (sources cited per claim). This file is the executable summary.

## The one law

**Never model from imagination or from primitives alone.** Every asset
starts from reference images placed in the scene as orthographic
planes, with proportions measured off them as numbers. Both historical
failures of this workflow (see the failure table) came from skipping
that step: code generated shapes, nobody designed them.

## Hard gates (an asset is not done until all pass)

1. **Reference gate** — at least a front reference (front + side for
   characters) is loaded into the Blender scene as image planes at
   final scale before the first vertex is placed. No reference, no
   modeling.
2. **Proportion gate** — landmark heights measured from the reference
   (ground, hem, belt, chin, eye line, brim, crown) are written into
   the build script as constants, and the blockout matches them before
   any detail exists.
3. **Silhouette gate** — a flat-black render (front/side/back) reads
   instantly as the subject. Judged on the render, not the script.
4. **Blocks test** — if a viewer could describe the model as "a bunch
   of blocks/primitives put together", it fails, however beveled or
   subdivided it is. Primitive *silhouettes* may never survive to the
   final mesh.
5. **Side-by-side gate** — final render and reference at identical
   framing, landmark lines compared. Landmarks within ~3% of total
   height or the model goes back.
6. **Hero-piece gate** — for a kit, ONE piece is built to full standard
   and approved by the owner before any batch production. Never batch
   an unproven shape language.
7. **Silhouette-score gate** — for reference-driven builds, the front
   render's silhouette is scored against the reference's with
   `scripts/silhouette_score.py` (IoU after bounding-box
   normalization) and the number is reported with the QC set. A
   block-in around 0.5 is normal; the score must climb every round
   and reach roughly 0.85+ before the asset is called matched. The
   number never replaces the eyeball gates — it catches what the eye
   rationalizes ("looked close for three rounds" is how mismatches
   ship). Renders score from their alpha channel; drawings and
   photos segment by darkness/brightness.

## The pipeline (in order; do not skip stages)

### 0. Reference & proportions
- Generate or gather the reference (front orthographic, neutral pose,
  flat background; side view too for characters). Save it under the
  project's `assets-3d/refs/`.
- Measure landmarks as fractions of total height. Write them down in
  the build script header. Decide the **shape language** deliberately:
  circles = friendly, inverted triangle (wide base) = stable, squares
  = sturdy. An unbroken egg/oval is *not* a shape language — it has no
  landmarks.
- Place the refs in the scene as image planes (`bpy.data.images.load` +
  Empty image objects, or mesh planes with the image as emission
  material), scaled so the character's height on the plane equals the
  target height in units, one on the front axis, one on the side axis,
  offset behind the modeling space.
- **One view is not a reference set.** A single front image
  underdetermines depth: generation from it produces a paper-thin
  model — the picture pasted in with a bit of volume, gaps where the
  unseen side had to be invented. For anything with real form, get
  front + side (and back for characters) before building; where only
  one view exists, the side profile is *designed* deliberately and
  the side silhouette gate is judged as strictly as the front.

### 1. Blockout (primary forms only)
- Build only the 3–6 primary masses (torso mass, head, limbs, the
  asset's big parts) at the landmark heights. Sculpt route: overlapping
  closed primitives → Voxel Remesh (start ≈ height/40) → Clay Strips /
  Grab / Smooth. Poly route: profile lathes / shaped cages built
  *from the landmark table*, front **and** side profiles both honored
  (a pure lathe is round in plan view — real bodies aren't; scale or
  profile per axis).
- Render the silhouette gate NOW. Fix proportions here — everything
  later is expensive.

### 2. Structure (secondary forms + topology)
- Add the forms that make it *designed*: face planes (brow ridge, eye
  sockets as actual indentations or inset geometry, nose as a modeled
  form, cheeks), costume structure (collar with a held edge, cuffs,
  a belt the torso narrows into — not a band floating on the
  silhouette), footwear built from a **foot profile** (extrude the
  side silhouette of a boot; never a flattened box/sphere "shoe blob").
- Cage rules (subdivision work):
  - Edge loops ring every feature (eyes, mouth, neck, shoulder,
    elbow, wrist) and follow the form's flow; loops perpendicular to
    bend axes where things bend.
  - Held edges come from **support loops** (2-edge rule: one loop each
    side; loop distance = bevel radius) *or* weighted creases
    (Shift-E) — pick one system per asset.
  - Poles park on flat/hidden areas; no triangles/poles on curved
    visible surfaces (they pinch).
  - Judge at Subdivision Level 2. Wrong at L2 = topology bug; never
    raise the level to hide it.
- Appliqué warning: small spheres/caps pasted onto a big form (dot
  eyes on a sphere head, blob "beard") are decoration, not structure.
  Features must be *shaped into* the form or built as forms with their
  own edge flow that intersect the main form convincingly.

### 2b. Panels, prints and recesses on a formed body

- **Panels are shells, not plates.** A grille, face plate or screen that must
  read as part of a rounded body is built as a surface-following shell:
  ray-cast its vertices onto the real body surface, offset along the surface
  by a small constant lift, and solidify *inward* so the rim buries into the
  body all the way around. Corner arcs are sampled from the body's own
  radius. A flat plate placed in front of a curved face always betrays
  itself — overhanging lip, dark gap strip, kinked corner.
- **Recesses are real geometry.** An indented channel framing a panel (the
  pressed-in groove a grille sits in) is a boolean cut whose floor is an
  offset of the body surface, so the groove depth stays constant around
  corners and edge rolls. Re-seat the panel on the recess floor afterwards;
  never fake the groove with texture or a dark line.
- **Prints go under the perforation.** A graphic printed on a perforated
  panel lives inside the panel's own material (or on the baffle beneath),
  and the perforation mask drives both the alpha and the graphic's surface
  colour to hole-dark at every dot. The dots then structure the graphic at
  the same contrast as the bare panel. A graphic laid over the holes reads
  as a smooth decal — a different surface glued on.

### 2c. Build in pieces; iterate without regressing

- **Characters are assembled, not summoned.** Build the parts as
  deliberate pieces — head, torso, limbs, costume/armour pieces —
  each passing its own silhouette check, then join them into the
  form. A single monolithic pass at a whole character reliably
  produces unmerged pieces sticking out of a distorted base, wrong
  anatomy in the details (thumbs on the wrong side of the hands is
  the classic tell), and blobs where structure should be.
- **Anatomy is specified, never assumed.** Handedness and anatomy
  facts go in the build spec (thumbs inboard in a neutral pose,
  elbows/knees bend the right way) and get their own line in the QC
  renders — a generator with perfect references still ships mirrored
  hands if nobody checks.
- **Label versions in the scene** (v1, v2, … side by side, version
  text in the render) so progress — and regress — is visible at a
  glance.
- **Every feedback round is diffed.** Compare the new version against
  the previous one and list what changed *outside* the requested fix.
  Iteration degrades silently: a round asked to close gaps opened a
  new one elsewhere; a round asked for detail removed it somewhere
  else. A regression found in the diff is fixed before the round
  counts.
- **"More detail" means structure, never polygon count.** A detail
  pass names the features it adds (a brow, a seam, a claw). Raising
  subdivision or smoothing a deliberately faceted low-poly style is
  a regression, not detail — the style is part of the spec.

### 2d. Cloth is sewn and draped, never sculpted

- **Garments are patterns, not sculptures.** Robes, capes, cloaks,
  dresses and shawls are built the way real clothes are made: flat
  panels defined as 2D outlines (the GarmentCode idea — panels and
  seam pairs described in code), stitched at the seams, pinned where
  the garment hangs from (shoulders, waist, neck), and **draped with
  the cloth simulator over the body form**. The simulated drape is
  the garment. A robe shaped by scaling a cone or pushing vertices
  carries its maker's hand in every fold and fails the blocks test
  as a tent with arms.
- **Sim discipline:** drape over the *finished* body form (collision
  object), pin groups only at true hang points, bake/settle the sim
  fully before judging, and freeze the settled frame as the mesh.
  Folds must come from the sim's physics, not from a displacement
  texture faking them.
- **Flat means flat.** A pattern authored as a 3D shell already
  hugging the body (a lathe at near-final radii, a tube along the
  limb) defeats the sim: the physics only settles it a few
  centimetres, and the silhouette and folds remain the modeller's,
  not the cloth's — it reads as modelled shapes no matter how real
  the bake is. Patterns start as true 2D shapes in a plane (a
  circle-skirt annulus lies horizontal, panels hang planar), with
  only the pin line placed on the body; the garment must *fall*
  into its shape. If the pattern's rest shape already looks like
  the finished garment, it is not a pattern.
- **Proof frames for new garment types.** For the first garment of
  a new type, capture the fall itself (pattern flat, mid-fall,
  settled) and judge those frames before assembling. Step the sim
  continuously frame by frame and take *mesh snapshots* at
  checkpoints — rendering between frame jumps can stall the point
  cache, after which later frames silently repeat an early state
  (identical checkpoint renders mean a stalled sim, not settled
  cloth).
- **Contact kills the read.** Cloth that settles *onto* a smooth
  convex surface reads as that surface, whatever the pattern —
  strips lying on a chest render as one sheet with scratch-like
  gaps. Separation reads only when cloth hangs free of the body
  (below a waist, past a shoulder tip) or when layers sit at
  genuinely different depths so edges cast shadows on the layer
  beneath. Design the hang so the visible parts are the free
  parts; don't expect pattern detail to survive contact.
- **Nothing fat at the pin line.** A collision proxy with real
  bulk placed at the pin ring (a cowl torus, a shoulder pad)
  dams the fall: cloth piles behind it, balls up, and a few
  particles can explode out of the mesh entirely. Keep the pin
  line's own neighbourhood thin, and after freezing, sanity-check
  the garment's bounding box — a sim can hide vertices metres
  away and still render plausibly at a glance.
- **Panel frames for limbs.** Never derive a panel's offset
  direction from cross products of the limb direction alone: for
  a downward-hanging limb the "up" you get can point backward,
  and the panel then drapes behind the limb. Lay limb panels
  against the limb's *outer* side using the body's horizontal
  radial direction, and verify placement with a bounding-box
  readback (which side of the body the panel ended on) before
  rendering anything.
- **After the drape:** run a quad remesh pass (QuadriFlow, or a
  QRemeshify-style clean-quad retopo) on the frozen cloth before
  detail work — sim meshes are triangulated soup and shade badly.
- **Tatters and hems are post-drape work:** ragged hems are geometry
  (strand strips of falling length cut into the hem) plus an
  alpha-torn edge texture, added after the drape settles. A clean
  sim hem on a character whose reference hem is shredded is a
  silhouette mismatch the score gate will catch.
- **Ease makes folds.** A pattern cut to the body's measurements
  hangs tailored and smooth. Folds come from surplus fabric: cut
  the circumference generously, growing away from the pins, so the
  excess gathers and falls. A drape that reads as a smooth cone
  means the pattern is too tight, not that the sim is too short.
- **Wraps are open panels.** A garment that crosses over itself
  (wrap shawl, crossed robe front) is built as two open panels
  pinned along the neck/shoulder line with *staggered* free ends —
  symmetric ends collide head-on and knot at the crossing. A closed
  lathe in that role always reads as a cape or poncho.
- **Drape over proxies, not frozen garments.** A frozen cloth mesh
  (with its solidify shell) is a heavy, fold-detailed collision
  target that makes the next garment's solve crawl. Build a smooth
  low-poly proxy on the frozen garment's silhouette and drape
  against that; the resting shape follows the silhouette.
- **Clearance is a number, checked before the sim.** If a panel is
  born intersecting a collision shell (gap smaller than the cloth
  collision distance plus the target's collision thickness), the
  solver crawls or explodes. Measure the pattern's clearance
  against every collision surface numerically before launching.
- **Free ends misbehave.** A cloth tube end hanging past a joint
  (a sleeve past the wrist, a flared cuff) flips and crumples in
  the settle. End sleeves at the wrist and let the hand emerge.

### 3. Detail & Geometry Nodes assists
- Tertiary detail last, at a resolution that can hold it (Dyntopo
  after proportions lock; remember Dyntopo/remesh destroys colour
  attributes — paint after).
- Geometry Nodes is for **distribution and parametric forms**, never
  for the hero form itself. Use it for: ornament/light scatter on
  foliage, garlands/ropes along curves, snow caps from up-facing
  faces, stud/bead rows along trim. Recipes:
  `references/geometry-nodes-recipes.md`. Realize instances only at
  the export bake.

### 4. Colour zones
- Vertex colours (attribute `Col`, CORNER domain) are the texture-free
  zone system for Roblox: MeshPart.Color white × baked zones.
- Paint per-part before joining; split loops at zone boundaries to
  stop bleeding; author sRGB values and compensate for the wash-out
  (renderers treat them linearly — boost saturation/depth, keep
  near-whites near-white).
- Greyscale check: desaturate the preview — face/beard/coat/boots must
  still separate by value. If they merge, the *forms* are underbuilt;
  go back to stage 2, don't just recolor.

### 5. Export
- Apply all transforms (scale especially — unapplied scale corrupts
  bevels, normals, and the export size). Recalculate normals outward.
- FBX: axis Up = Y, Forward = −Z, Apply Scalings = Unit Scale, 1 unit
  = 1 stud, origin at ground centre, object facing −Z.
- Budgets: hard ceiling 20k tris/mesh (Roblox importer, current docs);
  design ≤ 8k props, ≤ 15k hero characters, prefer 2–5k for ordinary
  stylized characters. Decimate *after* the QC renders if over.
- Full spec: `references/roblox-export.md`.

### 6. QC renders & gates
- Standard set: 3/4 beauty render (Cycles, three-point light, ground),
  front ortho render, silhouette render, side-by-side sheet
  (reference | model, same framing, landmark lines drawn).
- **Multi-angle check set, every round:** front, side, back and 3/4
  renders are produced and *looked at* at every QC pass, not only
  the hero angle (the BlenderProc lesson: render the build from
  every side on purpose). Defects live at unrendered angles —
  mirrored hands, unmerged pieces, a profile that was never
  designed. A round checked from one angle is not checked.
- **Score the silhouette every round** (gate 7) and print the number
  in the QC report next to the side-by-side, with the overlay image
  (reference red / render cyan) on the sheet.
- Run every gate in §"Hard gates" against the renders and **report the
  results factually**, including what is still off. A render you
  haven't looked at is not a QC pass.

## Variations on a proven asset

Once a hero asset passes the gates, generating **variants** of it —
proportions, colours, outfits, body types — is fast, legitimate
work: a spread of drafts the owner can react to, test in-engine, and
pick winners from. Rules:

- Vary the finished asset; don't regenerate from the reference.
  Structure, topology and (when present) the rig and weights carry
  over — that's the point.
- Variants are drafts for selection, not finals. The winner goes
  back through the gates before it ships.
- Expect and check the standard failure modes: every variant keeps
  the identical head/face, "variation" that is only a colour swap,
  and incoherent proportions (a heavy-set body on a pinched waist).
  A variant set where only the palette changed is one variant, not
  a set.

## Failure-mode table

| Symptom | Root cause | Fix |
|---|---|---|
| "A bunch of blocks put together" | Final mesh = beveled primitives; no form work; blockout shipped as final | Back to stage 1: rebuild primary forms as shaped masses (profiled lathes, extruded silhouettes, sculpt+remesh); primitives are scaffolding only |
| Smooth but blobby / plush egg ("looks worse") | Subdivision applied to unstructured forms; no landmarks; lathe-only proportions (huge belly, tiny legs); features as appliqué blobs | Proportion landmarks from reference; build secondary structure (face planes, collar, seated belt, real boots); give the silhouette a waist, a hem line, a chin line |
| Face reads as stickers on a ball | Eyes/nose/beard pasted onto a sphere; no brow, sockets, or edge flow | Model the brow ridge and eye area as geometry; nose as an intersecting form with its own shading; beard as a shaped shell whose top edge flows under the mustache, hem waved by design |
| Belt/trim floats like a life ring | Subdivision shrinks the body profile after the band was fitted | Fit trim to the *post-subdivision* profile, or build trim as lathe bands whose edges embed into the body |
| Wobbly highlights, pinching | Uneven support-loop spacing, sliver faces, poles on curved areas | Even the loops, dissolve slivers, move poles to flat/hidden spots |
| Colours look pastel in engine | Vertex colours authored as sRGB but rendered linearly | Richness pass when painting: boost saturation (s^~0.7) and deepen saturated colours slightly; keep near-whites clean |
| Model huge/tiny in Studio | Unapplied scale / wrong FBX unit setting | Apply transforms; Apply Scalings = Unit Scale; verify bounding box in studs before export |
| Dark or inside-out patches in Studio | Flipped normals | Recalculate outside; check Face Orientation before export |
| Scatter modifier replaced the mesh with instances | GN graph forgot to join the source geometry back | Join Geometry node takes source + instances (recipes file) |
| GN graph crashes on Blender 4.x | Built with pre-4.0 `inputs.new()` API | Use `tree.interface.new_socket(...)` |
| Whole asset renders WHITE (or unshaded) after adding a GN scatter, though every part's vertex colours check out | Realizing instances leaves an **empty material slot** on the host mesh; on join, every polygon keeps material_index 0 (the empty slot) and the appended vertex-colour material is never used | Clear the host mesh's material slots right after applying the GN modifier (`obj.data.materials.clear()`), before joining/painting. Diagnose by printing the joined object's material list — `[None, 'VCOL']` is the tell |
| Panel reads as a separate plate stuck on the body (lip, gap strip, kinked corner) | Flat panel placed in front of a curved/rounded face; its edges and corners cannot follow the form | Rebuild it as a surface-following shell (see "Panels, prints and recesses"): ray-cast onto the body surface, solidify inward so the rim buries in, corner arcs from the body's own radius |
| Graphic on a perforated panel looks like a smooth sticker | Print composited over the perforation, so the holes never interrupt it and it follows different surface logic than the panel | Print under the perforation (see "Panels, prints and recesses"): the mask drives the graphic's surface colour to hole-dark at every dot, so the dots structure it at full panel contrast |
| Paper-thin model, like the picture pasted in with a bit of volume | Built from a single 2D view; depth extrapolated instead of designed | Get front + side references; design the side profile deliberately; judge the side silhouette as strictly as the front |
| Thumbs on the wrong side of the hands; mirrored anatomy | Handedness never stated or checked — references alone don't enforce anatomy | Put anatomy facts in the build spec; add a handedness line to the QC renders (thumbs inboard in neutral pose) |
| "More detail" round made it smoother and worse | Detail read as polygon count; subdivision/smoothing applied over a deliberately faceted style | A detail pass names the structural features it adds; smoothing/subdivision changes are forbidden unless requested; re-check the style after the pass |
| A fix round broke something that was already fine (new gap, lost feature) | Whole-model edits with no diff against the previous version | Label versions side by side; diff every round and list changes outside the requested fix; fix regressions before the round counts |
| Pieces stick out as separate unmerged objects (an ear, a blob on the torso) | Parts placed but never joined or fused into the form | Join/boolean pieces deliberately (blender skill: join discipline); verify the final object count matches the spec |
| Variant set all share one head, or differ only in colour | Variation applied to materials/proportions only; structure untouched | Vary structure per variant (head, silhouette, outfit pieces); a colour-only change counts as one variant |
| Robe/cloak reads as a cone or tent with arms stuck on | Garment sculpted or scaled from a primitive instead of made as clothing | Rebuild as sewn panels pinned at the hang points and draped with the cloth sim over the body form (see "Cloth is sewn and draped"); quad-remesh the frozen drape |
| Silhouette "looked close" for several rounds but never actually matched | Eyeball-only QC; the eye adapts to the model and stops seeing the reference | Score every round with `scripts/silhouette_score.py` and work to the number + overlay; a flat or falling score means the form is wrong, not the lighting |
| Cut opening (hood, mouth, porthole) has a staircase / stepped edge | Faces deleted by a direction predicate: the boundary follows the sphere's ring/segment grid at face granularity, and denser tessellation only shrinks the steps | Cut with a Boolean DIFFERENCE against a smooth cutter solid (ellipsoid/prism) placed over the opening; apply with the EXACT solver, then solidify |
| Silhouette score stuck implausibly low (~0.3) no matter what changes | The reference image can't be segmented: a dramatically side-lit render with a glowing backdrop defeats luminance thresholding (shadowed subject darker than the backdrop) | Score against a flat reference instead — the concept drawing (dark on light) or an alpha render; treat the trend as signal only when the reference mask is clean, and check the overlay before trusting any number |
| Cloth sim crawls (10× the expected time) or never settles | Panel born intersecting a collision shell, or draping against a heavy frozen-cloth collision target | Verify clearances numerically (gap ≥ cloth distance + collision thickness) before launching; drape against a low-poly silhouette proxy of the frozen garment |
| Assembly material edit "did nothing" — appended parts render with the old palette | Library appends duplicate materials (`Cloth.001`, `Cloth.002`, …); the edit hit the canonical copy the objects don't actually use | Remap appended objects onto the canonical material in the assembly script *before* editing ramps; verify by reading back each object's material and ramp values |
| Draped garment reads as a smooth cone / poncho despite a full sim | Pattern cut near-tailored (no ease), or a wrap garment built as a closed lathe | Re-cut with surplus circumference growing away from the pins; build wraps as two open panels with staggered ends (see "Cloth is sewn and draped") |
| "It doesn't look like a cloth simulation" — folds read placed, garment reads as modelled shapes, even though a cloth bake exists | The pattern started as a 3D shell at near-final shape, so the sim had almost nothing to do; the form is the modeller's, not the physics' | Rebuild the garment from a genuinely flat 2D pattern (plane/annulus, only the pin line placed) and let it fall; show proof frames of the fall (flat / mid-fall / settled) before assembling |
| Sim checkpoint renders at later frames are byte-identical to an early frame | Rendering between frame jumps stalled the point cache; the sim stopped advancing and later "settled" frames are a mid-fall state | Step continuously frame by frame with no renders interleaved; take evaluated-mesh snapshots at checkpoints and render those afterwards |
| Sleeve/panel drapes on the wrong side of a limb (behind it) or floats off it | The panel's offset frame was derived from cross products of the limb direction; for a downward limb the computed "up" points backward | Offset along the body's horizontal radial direction so the panel lies on the limb's outer side; verify with a bounding-box readback before rendering |
| Garment piles up at its pin line, balls into a wad, or a few vertices end up metres away | A bulky collision proxy (cowl torus, pad) sat at the pin ring and dammed the fall; the solver exploded the trapped particles | Keep collision geometry at the pin line thin; after freezing, sanity-check the bounding box — exploded verts can hide inside a plausible-looking render |
| Pattern strips/petals lying on the body read as one sheet with scratch-like gaps | The strips settled onto a smooth convex surface; contact removes the depth and shadow that make separation read | Hang the visible parts free of the body, or stack layers at genuinely different depths so edges cast shadows; pattern detail alone doesn't survive contact |

## Scripting notes (headless Blender via bpy)

- Build scripts live beside the assets (`assets-3d/build/`), run with
  `blender --background --python build_<asset>.py`. Keep a shared lib
  for primitives/paint/export/render so every asset gets the same
  pipeline and preview setup.
- Everything measurable goes in the script header: landmark table,
  palette, tri budget. A reviewer should be able to check the script's
  numbers against the reference without opening Blender.
- Custom geometry beats primitives for designed shapes: profile
  extrusion for footwear/profiles, angle-aware lathes (radius varies
  with angle for front/back asymmetry), vertex displacement along
  designed curves (hat flops, beard hems) with subdivision applied
  *after* shaping.
- Preview renders are part of the build, not an afterthought: the
  script ends by rendering the standard QC set.

## References in this skill

- `references/geometry-nodes-recipes.md` — three production GN recipes
  with full node wiring (scatter, garland-along-curve, snow cap).
- `references/roblox-export.md` — Roblox MeshPart delivery spec.
- `references/qc-gates.md` — the gate checklist as a fill-in form.
- `scripts/silhouette_score.py` — the gate-7 scorer: IoU of the
  render's silhouette against the reference's, with a red/cyan
  overlay for the QC sheet (numpy + Pillow + scipy, no Blender).

## Companion skills (adopted Nov 3, 2026)

This skill is the taste and QC layer: what good looks like, and the
gates an asset must pass. Two adopted companions supply the technical
layers beneath it:

- **`blender`** (MartinRapcan/blender-claude-skill, MIT) — bpy
  correctness: data-API over context-dependent operators, join vs
  boolean vs parent discipline, normals and manifold checks, color
  spaces, numeric render verification (`verify_render`), and the
  failure-mode table for headless scripts. Its scripts hard-require
  Blender 5.x (version assert, 5.x-only light APIs); the doctrine and
  references apply on any version. Always run headless builds with
  `--python-exit-code 1` so a crashed script cannot look successful.
  Run its scripts on a Blender 5.x install kept beside the older
  pipeline Blender; migrate a project deliberately, not by accident.
- **`blender-image-to-3d`** (majidmanzarpour/blender-game-skills, MIT)
  — the measured version of these gates for image-to-3D work:
  silhouette IoU and band-width tolerances via `compose_review.py` /
  `world_gate.py`, `validate.py` topology and budget checks, and
  `roundtrip.py`, which re-imports an export into a blank scene and
  renders what actually arrived. Run validate + roundtrip on game
  exports before they leave this machine. Scripts load on Blender
  4.0.2; the skill's stated floor is 4.2, so treat deep-pipeline
  results on 4.0.2 with care.
