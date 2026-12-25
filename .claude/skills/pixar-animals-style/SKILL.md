---
name: pixar-animals-style
description: Visual style system for 3D animated-feature ads and clips with clothed, upright, talking adult animals (the Pixar / Zootopia look). Use it to write, fix or check prompts for Nano Banana Pro (character sheets, start frames, edits) and for Kling, Veo or Seedance (image-to-video) via kie.ai or Higgsfield, and to QA the results. Use it whenever the user wants images or video of animal characters in that big-studio animated look, even if they only say "Pixar style", "like Zootopia", "3D cartoon animals", "talking animals video", "character sheet", "start frame", "Kling prompt", "пиксар", "в стил Пиксар", "като Зоотопия", "анимирани животни", "анимация с животни", "3D анимация", "анимационно видео", "герои животни", "лист на героя" or "начален кадър". Covers character design, fur and feathers, motion, 9:16 camera, light and color, sets, product stand-ins, consistency across shots, prompt templates, per-model notes and a QA checklist. Style only, not scripts, hooks or voiceover.
---

# Animated-feature animal style

This skill is the look of big-studio 3D animated features with talking, clothed animals, written as craft rules you can put into prompts. It is for ORIGINAL characters only (our ad cast: an adult tabby cat, a walrus, a flamingo, a snowy owl, a brown bear). It never copies a film's characters, designs or shots. Studio, film and character names are only in this file's trigger list. They never go into a prompt: generators refuse them, and we do not copy.

The depth is in `references/`:
- `look.md`: character design, fur, feathers, skin, clothing, scale
- `motion.md`: acting, timing, gaits, faces, lip sync
- `camera-light.md`: lenses, framing, 9:16, lighting, color scripts, environments
- `ai-prompting.md`: what works and fails in Nano Banana, Kling, Veo and Seedance, with working fragments
- `reference-links.md`: curated reference images, grouped by what each one teaches
- `sources.md`: every source used

## The single most important thing

**Make a believable caricature of a real adult animal. Never make a cute generic AI cartoon.**

Anatomy, weight and timing come from the real species (muzzle, ears, paws, tail, gait). They are pushed into simple, appealing shapes. Every surface is art-directed rather than hyper-real: soft light, groomed fur, simplified detail, a real camera. The default AI output is the opposite of this look, and audiences reject it as "the AI cartoon face": baby proportions, giant glossy eyes, a bean mouth, plush fur, floaty motion.

Ask three questions of every frame:
1. If it dropped to all fours, would it still read as a real member of its species?
2. Does it read as an adult?
3. Is every shape simple and every surface soft?

## Character design

**Shape language**
- Build each head from 2-3 primary shapes, for example a soft gumdrop skull, almond eyes and triangle ears. The silhouette must read before any fur goes on.
- Give the whole cast one shared shape family and let species detail tell them apart.
- Shapes say something: massive rounded shoulders mean strength, a heavy pear body means weight. Exaggerate boldly, then pull back a little. Timid stylization gives the "too real but not real" middle, which has no appeal.
- Commit to the animal: a real muzzle or beak, species ears, feet and tail. A human covered in fur reads as ugly and uncanny.
- Keep one stylization level for every character and the set. Do not mix a grounded mammal with a rubbery toon.

**Adult proportions** (all our characters are adults)
- Use a smaller head relative to the body, features set higher on the face, a longer muzzle bridge and a wider jaw. Eyes are almond-shaped, about 1.5x real size, with brows close to them.
- Confident or older characters get heavy upper lids partly covering the iris, under a strong brow ridge.
- Avoid child cues: a big head, features set low, big round eyes, a small nose with a sunken bridge.
- Big species (bear, walrus) have a pear- or barrel-shaped torso, a relatively small head and short thick legs. Small species (the cat) have a larger head ratio but keep the adult cues.
- Use a hybrid lower body: human-like hips and legs under a species-true torso, head and tail, so the character stands upright and trousers fit. Every species keeps its own posture.

**Eyes, brows, muzzle**
- Mammal eyes are human-style: white sclera, a colored iris and a round pupil, facing forward. Each eye is a glossy sphere with lids wrapping around it. Pupils converge slightly inward. Choose the iris color on purpose.
- Bird eyes and beaks stay bird-true. Give birds "lid brows", sculpted feather ridges or tufts above the eyes that move.
- Every eye has a soft catchlight. Without one it reads as dead.
- Every species needs a brow that can move, blended into the coat as a subtle marking. Large, high, high-contrast brows look like makeup.
- The muzzle flows into full cheeks, and smile lines carry into the cheek fur. A muzzle that looks glued on kills the smile.
- Keep face fur short and following the curves of the face. Push expression shapes slightly broader so they read through the fur.

**Paws, flippers, wings as hands**
- Keep species-true digits: soft paw pads and small claws for the cat and the bear, flippers for the walrus, wing-tip feathers for the birds. No five human fingers and no thumbs.
- Cat paws are round with soft toe beans. Cats hold things by pressing them between both paws.
- Flippers and wing tips pantomime arms and hands in small, motivated gestures.
- Keep paws away from sticky or messy contact, which turns them into "melted" hands. Put any mess on the face.

**Fur, feathers, skin**
- Fur is dense and strand-level and groomed in a directional flow. It has soft clumps, a few cowlicks and length variation: longer on the cheeks, chest and tail, short on the muzzle. A few stray longer hairs break the silhouette. Each strand is darker at the root and lighter at the tip.
- Fur is never plush, felt, uniform velvet "flocking", or glossy, wet or greasy.
- Strands keep real-world thickness whatever the animal's size.
- Coat color stays true to the species but is caricatured with warm and cool hues woven through it (violet-gray, blue-gray, cinnamon, cream). Push it slightly away from the background so the form reads.
- Keep pale zones (muzzle, chest bib, belly, inner ears) clean and luminous, not muddy.
- White coats and plumage are translucent. They read as warm off-white, shade to cool gray in shadow and glow at the edges when backlit.
- Feathers are layered individually, with curved shafts, and grouped into clean, readable masses.
- Thin bare skin (ears, nose, paw pads, flamingo legs, walrus hide) glows warm where light passes through. Leathery skin is soft and organic and folds as it bends.
- On chunky, simple forms, get richness from the materials: subtle color variation, slightly darker "pooling" in crevices.
- Identity markings (whisker-spot rows, freckles, mouth-corner marks, eye-ring color) are written into the character sheet and stay identical in every frame.

**Clothing, scale, crowds**
- Clothes are tailored to each species' body in real fabric at the right scale, never stiff doll clothes and never a circus tent. They have visible stitching and seams, and the colors are simple and solid so the body masses read.
- Fur flattens under collars, straps and waistbands. It never pokes through cloth.
- Keep true relative sizes between species. Size props to the animal that owns them, because the scale gap is a reliable gag.
- Every background animal is unique in coat, build and outfit. There are no humans anywhere.

### Our cast: species notes

- **Adult tabby cat.** Medium adult build with a longer muzzle than a kitten, almond eyes and whisker pads flowing into the cheeks. Round paws with toe beans and no thumbs. Short dense striped coat: grey tabby with blue-gray, violet-gray and cream, or ginger with cinnamon. A ginger coat pops against blues. Motion: the ears lead every turn, one at a time. Whisker and nose speed shows alertness. The tail acts and counterbalances. The spine coils and stretches in a bound. The cat lowers its head to the cup.
- **Walrus.** A massive barrel torso with a small head, a strong brow ridge, heavy lids, whisker pads and tusks. Front flippers gesture like arms, small and motivated, with no fingers. Leathery hide with soft folds. Motion: heavy, slow to start and slow to stop. The belly and blubber jiggle a beat after each step, then settle. Mouth shapes stay narrow around the tusks. Being a non-cute species, it gets broad, endearing expressions and a shrug-like gesture adapted to its body.
- **Flamingo.** Bird-true anatomy with a long neck and legs and a distinct silhouette. Plumage is clean and simplified and grouped into masses. Wing-tip feathers fan out and pinch like a hand, with no fingers. The legs and the base of the beak glow slightly where light passes through. Keep the key light near-neutral so the pink does not shift purple. Pink pops against teal or aqua. Mood shows through fluffed or sleeked feathers and head tilts, and feather tufts work as brows.
- **Snowy owl.** A plump round mass with facial-disc feathers and bird-true eyes and beak. The plumage pattern is identical in every shot. White feathers are warm off-white, cool gray in shadow and glowing at the backlit edges, so name the light direction. A white owl reads well against a warm dusk. Wing tips pantomime hands.
- **Brown bear.** A heavy pear-shaped body with a small head and short sturdy legs. Paws have pads and small claws. The coat is clumped, shaggier on the heavy areas, keeps its color in the shadows and gets a separating rim light. A brown coat reads well against cool green-blue. Motion: heavy, deliberate weight. On all fours the bear walks with a four-beat walk (legs land one at a time). When it speeds up, it shifts into a rolling "pace" (same-side legs swing together) instead of a trot. The shoulder blades rise and fall, and the paws plant with no sliding.

## Acting and motion

- Each species moves with its real weight, rhythm and gait. The emotion reads as human, but the timing and body mechanics stay animal.
- Give each clip one clear action with an obvious motive. Ban random extra gestures. Write visible physical motion ("ears flatten, tail tucks"), never mood words ("dynamic energy").
- Structure each action as small anticipation, then the action, then follow-through, then a settle. Heads, paws and tails travel on arcs. Make the middle of the move fast and the ends slow, because AI otherwise moves everything at one speed.
- Body parts move on offset timing: the shoulders lead, the head follows, and the ears and tail trail. After the stop, the tail, ears and feathers swing on for a moment and settle.
- Big animals are slow to start and slow to stop, and their soft tissue jiggles a beat late. Short fur stays tight to the body and never wobbles like jelly. Long fur, plumes and tail tips get the secondary motion.
- Soft bodies squash where they touch (a paw pressing into fur, a body leaning on a counter). Squash and stretch keep a constant volume.
- Paws plant with real traction and no sliding. In a walk, the shoulder blades and hips rise and fall and the body rocks gently.
- Dropping to all fours is a motivated beat, and viewers love it. So is a genuine animal instinct interrupting the human acting, such as an ear snapping toward a sound.
- Animals bring the head to the food or cup instead of lifting the cup to the mouth.
- Faces: eye darts snap with no slow drift. Characters blink on head turns. Subtle beats can move only the eyes. The whole body agrees with the emotion (fear pulls everything back).
- Restraint: one big reaction, a held pause, then quiet. No constant bobbing, smirking or chewing every syllable.
- Lip sync hits only the key sounds and keeps mouth shapes narrow, with the fangs hidden. Do the body acting first. Gestures land on the stressed words.
- A still pose stays alive with soft breathing, a tiny weight shift and a slow blink. End every clip by slightly overshooting the final pose, then settling into a still held pose for the last second. That gives a clean frame to cut on or chain from.
- Keep the world alive: leaves sway, fur and whiskers stir, and each background animal does its own small, different action.

## Camera and lenses (vertical 9:16)

- Treat the camera as a real cinema camera in a real place. Use only moves a dolly, crane, Steadicam or handheld operator could make, and allow small imperfections (slight focus lag, a gentle settle at the end of a move).
- Name the lens. Use a clean spherical prime look for everyday or "problem" beats. Switch to an anamorphic look (oval bokeh, gentle barrel distortion, soft horizontal flare) at the change or payoff beat. Use one lens family per beat.
- Focal lengths follow standard live-action practice: a wide 16-24mm close to the subject for spectacle, about 35mm for staging, 50-85mm for close-ups.
- Put the camera at the animal's own eye level. Go low for power or awe and high for smallness, on purpose only. For mixed-size two-shots, frame from the smaller animal's eye level looking up, or go wider to show both whole.
- Small creatures and props get a macro look: a camera close to the ground and very shallow depth of field.
- Save the tightest close-up (the whole head and both ears just inside the frame, a sliver of headroom, chin near the lower safe line) for the single biggest emotional beat. Never crop the top of a head or the ears: the owner's QA rejects heads cut by the frame.
- Use one camera move per clip. Keep the camera static for acting and dialogue. When the camera moves a lot, the character moves little.
- A locked-off camera means control, and subtle handheld means losing it. Use smooth dolly or track moves for reveals and the product, and a Steadicam sway for grounded scenes. Slow, motivated push-ins beat fast moves.
- Use shallow depth of field for character shots and deep focus for wide establishing shots.
- Named characters are always in focus. In a stacked two-shot, keep both sharp (deeper focus, or a split-diopter look); shallow depth of field is for singles. Background extras may be softly defocused but keep a clean, solid silhouette: never smeared, doubled or see-through.
- State the facing direction and the screen direction in every prompt, because each clip is generated separately.
- 9:16 safe zones: keep about 14% clear at the top, 35% at the bottom and 6% on each side. The face sits about 40% down from the top. Props and products sit at chest height inside that box. Stack two-shots in depth (one character large in front, one smaller behind) and never center-crop a wide frame. Generate natively at 9:16.

## Lighting and color

- Every light has a job: guide the eye to the face, set the time of day, set the mood, make the character appealing, and separate it from the set.
- Use a soft three-quarter key from a large source (never flat frontal), a gentle warm rim on the fur, soft global-illumination bounce, soft contact shadows and a catchlight in each eye.
- Shadows are rich and warm, with color and detail kept in the darks (deep red-brown, not black or muddy gray).
- Keep the key light near-neutral and let the surface colors carry the saturation. Colored light goes on the background or the rim, not on the face.
- Aim for the "best memory" of a place: simplified, glamorized, believable. Avoid hyper-real pores and wrinkles.
- Atmosphere creates depth: soft haze, visible light shafts, and dust that sparkles only inside the beams.
- Pick one of three looks per shot. **Standard** (the default): naturalistic, bright, warm. **Genre**: exaggerated cinematic staging and light for tension. **Emotional**: one bold color and a narrow value range, used only at the peak. For the rock-bottom or hook moment the background can drop to black, with a spotlight and a colored underlight.
- Write a color key for every shot before generating anything: time of day, dominant hue, accent. A typical arc is a muted problem, then a warming discovery, then a vivid payoff. Use 3-4 dominant colors per beat. Reserve one saturated accent (the product or the hero prop) and keep it out of the rest of the frame.
- Each character's signature color pops against a soft, complementary or pastel background. Warm against cool gives instant separation.
- Light follows the emotion. Shame sinks a character into shadow, and the turn has it step out into warm light. Choose weather and hour by feeling: golden-hour dusk is tender, fog is ominous, midday is carefree.
- Repeat the same look line in every shot prompt and color-match the clips in the edit.

## Environments

- The world is built by animals for animals: tiny doors next to giant doors, seats and counters for every size, with one mid-size animal as the scale anchor.
- Architecture is organic and rounded, with no perfectly straight lines and small nicks on the corners. It is a loving caricature of real places: buildings lean and sag a little.
- Give each location a habitat or climate light recipe (sun-drenched dry plaza, cool blue snow street with warm windows, misty green canopy) and keep it identical across shots of that place.
- Calm nature down: group foliage into simple clusters and keep the same stylization as the characters. Water is stylized, with sinuous simplified reflections, few small ripples and clean splash silhouettes.
- Each frame has one focal point and clear foreground, midground and background layers. Sets stay muted so the characters and the hero object pop.

## Product integration

- Two stand-ins: the pouch ("a small plain white pouch with a pink circle, no text") and the patch ("a small round plain pink patch", on the outer side of the upper arm just below the shoulder once the character uses it; never on the belly and never beside the navel, which looks wrong). In every close-up of the patch it must look like the real product, detailed, with "FitPatches" printed around its edge exactly as on the product photo: attach the product photo as a reference and check the spelling letter by letter (the one exception to "no text"). In medium and wide shots it stays a small round plain pink patch. The real pouch and patch are composited over them in the edit from the product photos in `ref/`. A generator never draws the brand, the label or any letters.
- Size the stand-in to the paw and hold it at chest height inside the safe box, unobstructed and facing the camera, lit slightly warm against a neutral background. Put product beats in locked-off or slow push-in shots and keep the stand-in steady for the whole clip: it does not rotate, and no paw, wing or prop crosses in front of it, so the cut-out can be laid over it cleanly (ffmpeg overlay, or the editor).
- The product is the frame's one reserved accent color.
- Paws hold it pressed between both paws or by an edge, never in sticky contact.
- Captions, prices, CTAs and every other piece of text are added in post as real type (see the `readable-video-text` skill).

## Consistency method

Keep every approved file in the project folder (`fb-ads/<date-name>/ref/`), named by role and shot, never by a studio, film or film-character name: `cat-hero.png`, `cat-sheet-past.png`, `cat-head.png`, `cat-body.png`, `kitchen-sheet.png`, `s07-start-t2.png`, `s07-kling-t1.mp4`. kie.ai result and upload URLs are temporary. When one has expired, upload the saved file again (kie.ai File Upload API; on Higgsfield, media_upload or media_import_url, which return a media_id) and use the new reference.
1. **Descriptors.** Write one descriptor paragraph per character (template below) and per location, and save them in the project bible. From here on, paste them word for word.
2. **Hero image** (one per character and build). kie.ai `nano-banana-pro`, `image_input: []`, `aspect_ratio: "9:16"`, `resolution: "2K"`. Prompt: the style block, then "A full-body view of [DESCRIPTOR], standing alone in a relaxed three-quarter pose on a neutral mid-gray seamless background." Make 3-4 takes, check each at full size and approve one.
3. **Character sheet.** `image_input: [hero URL]`, `aspect_ratio: "16:9"`, `resolution: "2K"`, with the sheet style block and the character sheet template. Approve it at full size. For an outfit or build change (for example the narrator plump in the past and slimmer now), attach the approved hero image and write "Using the provided image, change only [the outfit to ... / the body: visibly slimmer with a flat belly]. Keep the face, head, coat colors, markings, eye color and everything else exactly the same." Approve the result, then build a new sheet from it.
4. **Reference set.** From each approved sheet, crop the front close-up to `[role]-head.png` and the front full-body view to `[role]-body.png` (ImageMagick or Pillow). Seedance and Kling Elements use these two crops; Nano Banana uses the sheet. Make one location sheet per set.
5. **Shot list.** One row per shot: shot id, beat, characters (at most 3), place, color key (time of day, dominant hue, accent, which of the three looks), camera, action.
6. **Start frame** (one per shot). `aspect_ratio: "9:16"`, `resolution: "2K"`. In `image_input`, attach the sheet of each character in the frame, then the location sheet, in that fixed order, and name the order in the prompt: "The first attached image is the character sheet of the cat, the second is the character sheet of the walrus, the third shows the location." Prompt: the style block, then the start-frame template with every visible character's descriptor. Make 2-3 takes and approve one at full size.
7. **End frame or fix** (only when needed). `image_input: [approved start frame, the character's sheet]` plus the edit sentence ("Using the provided image, change only ..."). Always edit the approved original. Never stack more than two edits on an edited image.
8. **Image-to-video.** Use the approved start frame as the first frame (and the end frame where the route offers one), in 9:16: 5 s for Kling and Seedance, 8 s for Veo, with the per-model motion template. Make 2-3 takes, pick by face, fur, outfit, light and motion continuity, and QA at full size.
9. **Assemble.** Color-match the clips, then add the real product, captions and voiceover in the edit. Log every take in the shot log.

**Rules that hold it together**
- Paste every descriptor word for word, with no synonyms and no paraphrase. Add variation on top of it; never substitute.
- Attach each visible character's sheet to every image generation; a motion generation gets the approved start frame (hard rule 7).
- Once the start frame carries the identity, stop describing the face and body in the video prompt. Refer to characters by role only ("the cat") and write motion and camera. When two characters share a species, give each a fixed visible label plus screen position and use it in every motion prompt: "the grey cat in the coral swimsuit on the left", "the ginger cat in the blue swimsuit on the right".
- Generate start frames at 2K. If a frame is still soft, upscale it (for example with Higgsfield upscale_image) before animating, then QA it again at full size.

**Descriptor paragraph template:** `[name/role]: a fully adult anthropomorphic [sex] [species], about [age: a number, 25 or more], [body mass and shape], [head and muzzle], [eyes: shape, iris color, lids], [coat or plumage: base color, woven hues, pattern], [identity markings, exact], [paws/flippers/wings as hands], wearing [outfit].`

Example (the narrator cat): *DESI: a fully adult anthropomorphic female grey tabby cat, about 54, [build for the scene: plump with a hard round belly in the past / visibly slimmer with a flat belly now], a gumdrop-shaped head with a longer adult muzzle and full cheeks, moderately sized almond-shaped warm amber eyes with slightly heavy lids, short dense grey tabby fur with blue-gray and violet-gray tints and a clean cream muzzle and chest, a short fluffy bob of fur on top of her head with a few silver strands, [her exact identity markings from the approved sheet], small gold stud earrings, round front paws with soft toe beans and no thumbs.*

**Shot log** (one row per take): shot id | model and route | start frame file | references attached | exact prompt | take number | verdict | reject reason.

**Drift fixes**
- Face or markings changing after several edits: kie.ai calls keep no memory, so the drift comes from editing an edited image. Go back to the approved original, attach it with the sheet, paste the full descriptor and make the change in one edit.
- Identity drifting across an extended clip: do not extend. Generate each clip fresh from the same approved reference, or use a still from the last good clip.
- The face drifting between references: give the face one source, the head crop plus the body crop from step 4 (crop the head out of the body view if it still drifts).
- The look drifting toward photoreal: state "do not make it photorealistic" and preserve the medium explicitly.
- The action playing in the wrong direction: spell out start position → direction → action → end position.
- Color shifts between clips: color-match in the edit.

## Prompt templates

**Style block** (put it FIRST in every hero-image and start-frame prompt, as written; Nano Banana defaults to semi-real when the character comes first. Sheets use the sheet style block below; edits use the edit sentence plus the descriptors):
```
A frame from a stylized 3D animated feature film with original character designs. Believable,
art-directed look, not photorealistic: simple appealing shape language, clean readable
silhouettes, anatomy grounded in the real species and boldly caricatured, one consistent
stylization level for every character and the set. Every character is a fully adult
anthropomorphic animal with adult proportions: a head modest relative to the body, features
set high on the face, a longer adult muzzle on mammals and a bird-true beak on birds,
moderately enlarged eyes with readable lids and brows (almond-shaped on mammals, bird-true on
birds), and a soft catchlight in each eye. Fur is dense and strand-level, groomed in a
directional flow with soft clumps, darker at the roots and lighter at the tips; feathers are
layered and soft; surfaces are soft and matte with gentle highlights only on eyes and noses.
Soft global illumination, a soft three-quarter key light from a large source, a gentle warm rim
light, rich warm shadows with color kept in the darks. Shot like a live-action feature on a
real cinema camera with real lens optics. Vertical 9:16, faces in the upper-middle of the frame,
full heads and ears inside the frame, nothing important near the bottom or the right edge.
Front paws, flippers and wing tips act as hands with species-true digits and no human fingers.
Every background character is an animal, no humans anywhere. No text, no letters, no logos,
no watermarks anywhere in the image.
```

**Sheet style block** (use it INSTEAD of the style block for character, outfit and location sheets; kie.ai `nano-banana-pro`, `aspect_ratio: "16:9"`, `resolution: "2K"`):
```
A professional reference sheet for an original stylized 3D animated feature film. Believable,
art-directed look, not photorealistic: simple appealing shape language, clean readable
silhouettes, anatomy grounded in the real species and boldly caricatured. The character is a
fully adult anthropomorphic animal with adult proportions: a head modest relative to the body,
features set high on the face, a longer adult muzzle on mammals and a bird-true beak on birds,
moderately enlarged eyes with readable lids and brows (almond-shaped on mammals, bird-true on
birds) and a soft catchlight in each eye. Fur is dense and strand-level, groomed in a
directional flow with soft clumps, darker at the roots and lighter at the tips; feathers are
layered and soft; surfaces are soft and matte. Front paws, flippers and wing tips act as hands
with species-true digits and no human fingers. Identical flat, even, soft studio light in every
panel on a neutral mid-gray seamless background. No text, no letters, no labels, no logos, no
watermarks.
```
**Character sheet** (after the sheet style block; `image_input: [approved hero image URL]`):
```
Based strictly on the uploaded image, matching its exact stylized 3D animated rendering. A
professional character reference sheet of [DESCRIPTOR PARAGRAPH]. Top row: four full-body
standing views of the same character: front, left profile, right profile, back. Bottom row:
three close-up portraits: front, left profile, right profile; in the profile views the
character does not look into the camera. Relaxed A-pose, consistent scale, every head, ear,
tail and foot fully inside its panel. An original character with a new silhouette and distinct
facial features, no resemblance to any existing animated film character. No panel numbers.
```
**Location sheet** (standalone, no style block; `aspect_ratio: "16:9"`, `resolution: "2K"`):
```
A location reference sheet for an original stylized 3D animated feature film. Believable,
art-directed look, not photorealistic: simple appealing shapes, organic rounded architecture
with no perfectly straight lines, a loving caricature of a real place, foliage grouped into
simple clusters. [LOCATION DESCRIPTOR]. Top: one wide view of the whole empty set in its light
recipe: [time of day], dominant [hue], one accent of [color], soft global illumination, rich
warm shadows. Bottom: three views of the same set from other angles: the reverse angle, the
main surface where the action happens, the doorway or window. Props by shape and color, scaled
for [the animals who use it]. No characters, no people, no signs, no text, no labels, no logos.
```
Never add a camera-model line to a sheet: it pushes the sheet toward hyper-real CGI.

**Start frame** (Nano Banana Pro, after the style block, sheets attached):
```
Shot: [shot size], [spherical prime / anamorphic] look, [focal length], camera at the eye level
of the [animal], [angle], [shallow depth of field / deep focus]. [CHARACTER A] faces [screen left /
right / camera], three-quarter view. Place: [LOCATION DESCRIPTOR]. Light: [time of day], [look:
standard / genre / emotional], dominant [hue], one accent of [color]. [DESCRIPTOR A]. [DESCRIPTOR
B, and where B stands: smaller, behind A, in the upper part of the frame]. The moment: [the pose
at the start of the action, expression written as physical detail]. Props: [by shape and color,
scaled to the animal]. [Product stand-in: a small plain white pouch with a pink circle, no text,
held at chest height / a small round plain pink patch on the outer side of the upper arm just below the shoulder]. Keep each
character exactly as on the attached sheet: design, proportions, fur colors and markings.
```

**Motion prompt, full form** (attach the approved start frame; no face description; the Kling, Veo and Seedance versions below are cut from it):
```
Keep the stylized 3D animated-film look of the image exactly: same character design,
proportions, fur, materials and colors. Do not make it photorealistic.
Camera: [ONE move: static locked-off medium shot / slow push-in / slow dolly], at the eye
level of the [animal].
Action, in order: 1) [small anticipation]; 2) [main action: starts at..., moves toward...,
ends at...]; 3) [follow-through: tail, ears, belly settle]; final second: settles into a
clear, still held pose.
Motion: the real weight of an adult [species], paws planted with no sliding, curved arcs,
a quick middle and an eased stop, body parts on slightly offset timing.
Ambient: [leaves sway gently, fur and whiskers stir, background animals each do a small
different action].
[The cat is silent.] No subtitles, no captions, no on-screen text, no cuts.
```
**Kling** (20-50 words; the start frame is `image_url`):
```
[ONE camera move], at the eye level of the [animal]. The [role] [start position], [one action
with direction], [end position]; [tail / ears / belly] [follow-through] and settles; holds still
for the last second. [One ambient motion]. [She/He] is silent.
```
Negative field: `melting background, warped face, extra fingers, extra limbs, human hands, human fingers, thumbs, childlike face, baby proportions, humans, jittery camera, morphing, extra cuts, subtitles, captions, text, logo, watermark`
Example (40 words): Static locked-off medium shot at the eye level of the cat. The cat lowers her head to the cup on the counter, sips, lifts her head and blinks slowly; her tail swings once and settles. Steam drifts. She is silent.
Elements and `@name` work only where the route offers them (Kling's own app, or Higgsfield Elements built from the head, body and sheet images). On kie.ai, rely on the start frame.
**Veo** (8 s; no apostrophes or quotation marks anywhere: write "the eye level of the cat", never the possessive):
```
High-quality 3D animated film look, soft cinematic lighting. Keep the character design,
proportions, fur, colors and framing of the first frame exactly; do not make it
photorealistic. Camera: [ONE move], at the eye level of the [animal]. The [role] [start
position], [one action with direction], [end position], then settles into a still held pose.
Paws, flippers and wing tips keep their animal shape, with no human fingers. [One ambient
motion]. The [role] is silent. No dialogue, no background music. No subtitles, no captions,
no on-screen text.
```
**Seedance** (use the route's own image token; `@Image1` here, everywhere):
```
Animate while fully preserving the stylized 3D animated-film look of @Image1: same character
design, proportions, fur grooming, materials and color palette. Do not make it photorealistic.
Define the [adult species + 2-3 fixed visible features] in @Image1 as the [role]. Camera: [ONE
move]. Foreground: [one motion]. The [role] [one action with direction], [one micro-movement:
a slow breath, eyes tracking left], then settles into a still held pose. Background: [each
animal does a small different action]. The [role] is silent. Paws, flippers and wing tips keep
their animal shape, with no human fingers. Soft ambient occlusion, expressive cartoon physics,
stable character faces throughout. No captions. No background music.
```

**Per-model notes** (details and working fragments are in `references/ai-prompting.md`; the same rules apply through kie.ai or Higgsfield)
- **Nano Banana Pro**: use it for sheets and start frames; Nano Banana 2 leans photoreal. Both models put human extras in the background unless the prompt says every background character is an animal. Art direction first, then narrative full sentences, not keyword lists. Phrase negatives positively ("an empty kitchen with no other characters in it"). For edits: "Using the provided image, change only [X]. Keep the character's design, proportions, fur colors and markings, lighting and framing exactly the same." Keep outline and cel-shading words out, because they flatten the image to 2D sticker art.
- **Kling**: 20-50 words. With a start frame, the text is a pure motion controller: camera, then action, then atmosphere. At most about 3 interacting characters per 5-10 s. Where the route offers Elements, register each character (up to 4 images) and call it with `@name`. Keep all keyframes in the same aspect ratio. Avoid contradictory framing (an extreme close-up that also shows the feet). Use the negative field from the Kling template above. Mouth control: "He is silent." works better than long mouth-closed lists. A start frame that clearly reads as 3D animation puts Kling into cartoon-style motion, which suits us. Newer versions may add their own cuts and beats.
- **Veo**: one action per 8 s clip with a compact style line ("High-quality 3D animated film look, soft cinematic lighting."). Do not use quotation marks or apostrophes anywhere (users report they can trigger burned-in subtitles; removing them helps but is not a guarantee), and end with "No subtitles, no captions, no on-screen text." Give it an approved first frame. It ignores fine timed acting, so take a good take rather than chasing a perfect one.
- **Seedance**: state that the stylized 3D medium is preserved. Define each subject once by 2-3 fixed features ("Define the adult tabby cat with amber eyes in @Image1 as the cat") and reuse that label. A separate headshot plus a full-body image beats a multi-view sheet. Give foreground, subject and background their own motion. Use small micro-movements (a gaze shift, a visible breath). Close with "soft ambient occlusion, expressive cartoon physics, stable character faces throughout. No captions. No background music." It rejects references that resemble existing characters, so keep designs original. It obeys "is silent" well.
- **Dialogue**: most shots are voiceover, so the mouth stays silent. For an on-camera line, generate the clip silent with a relaxed closed mouth. Then do a separate lip-sync pass with the final ElevenLabs audio on the route's current lip-sync model, and QA the mouth: narrow shapes, fangs hidden, no garbled teeth.

## Words that break this look (replace them in any bible or prompt before generating)

| Do not write | Write instead |
|---|---|
| big expressive eyes, large emotive eyes | moderately enlarged almond-shaped eyes with readable lids and brows |
| highly detailed, 8k, 4k, masterpiece, best quality | dense strand-level groomed fur, soft matte surfaces |
| front paws with short soft fingers | round front paws with soft toe beans, no thumbs |
| wing tips work like slender fingers | wing-tip feathers fan out and pinch like a hand, no fingers |
| young, little, baby, kitten, cub, chick, girl, boy, teen, kid, cute, adorable (about a character) | fully adult [species], about [age 25 or more] |
| young adult [species] | an adult [species], about [age] |
| chubby | plump, heavy or pear-shaped |
| long lashes, lipstick, curvy, sexy, seductive | outfit, accessories, coat markings and posture |
| tiny bikini, lingerie | an ordinary bikini or one-piece swimsuit, framed medium or wider (a small navel piercing on an adult character is fine as a detail) |
| any studio, film or character name, "[studio]-style" | the style block |
| bold outlines, cel-shading | leave out |

This skill replaces any older style line, such as the ones in fb-ads/2026-12-21-pixar-teniska/reklama.md and reklama-9min.md.

## What makes it look cheap

- The stock AI face: the same bean mouth, giant glossy symmetrical eyes and smooth skull on every species. "Large emotive eyes" in a prompt produces it.
- Baby proportions on adults (the "chubby animal, short legs, round belly, lively eyes" template gives plush cubs).
- A furry human, a glued-on snout, makeup brows, human fingers or thumbs on paws.
- Mixed stylization levels; normalized heights; stiff doll clothes; fur poking through cloth.
- Plush, felt or velvet-flocked fur. Wet, greasy, plastic or "painted concrete" surfaces. Photoreal pores on cartoon shapes.
- Detail tags ("highly detailed", "8k", "4k", "masterpiece", "best quality") and over-sharpening. These give plastic gloss and frozen clips.
- Hard point-light shadows with everything sharp (dated CG); muddy gray shadows; glassy or dead eyes; strongly tinted light that shifts a signature color.
- Floaty, constant-speed motion; sliding feet; jelly fur; random gestures; slow mushy eye drift; constant bobbing and smirking.
- A frozen background; human extras; cloned crowds; a cluttered frame with no focal point.
- Impossible camera swoops, several camera moves in one clip, a center-cropped wide shot.
- Studio or film words in the prompt, or a bare "[studio]-style" label instead of craft terms.

## Hard rules

1. Never put studio, film or character names in any prompt, file name or reference label sent to a generator.
2. Never copy a specific film's character design, costume or shot. Ask for original designs.
3. All characters are clearly adults, with adult proportions, faces and posture.
4. No human hands and no human fingers or thumbs on any animal. No extra limbs.
5. No text, letters, logos, labels or watermarks in generated frames. All text and the real product go in during the edit.
6. No humans in frame unless the brief asks for one. Every background character is an animal.
7. Every image prompt (hero image, sheet, start frame, edit) carries the descriptor of each visible character word for word, and that character's sheet goes into `image_input`. Motion prompts carry no descriptors: only role labels (plus Seedance's single 2-3-feature label), with the approved start frame as the first frame.
8. Nothing is delivered before it passes the QA checklist at full size.
9. The picture is never sexual. Sex, nudity and body talk stay in the voiceover; frames show only suggestion: a lamp switched off, a closing door, curtains moving, two glasses, the morning after. Never two characters in bed together, no kissing on the body, no undressing, no lingerie, no lingering or sexualized close-ups of the chest, hips or rear, and no camera that pans over a body. A product close-up of the patch on the upper arm is fine when it is framed like a product shot, static. Swimwear is ordinary beachwear (a one-piece or a sporty two-piece), framed medium or wider. Female characters read as female through outfit, accessories, coat markings and posture, never through long lashes, lipstick, curves or a pin-up pose.

## QA checklist (every image and clip, at full size, before delivering)

How to check at full size: open the downloaded original (2K) file with the Read tool, never the route's preview or a thumbnail; for a sheet, also crop and open each panel. For a clip, extract frames at native resolution and open them: `ffmpeg -i clip.mp4 -vf fps=2 frames/%03d.png`, plus the last frame with `ffmpeg -sseof -0.1 -i clip.mp4 -frames:v 1 frames/last.png`.

Reject and regenerate if any box fails (the owner's rules come first):
- [ ] No character or head cut off by the frame edge; full heads and ears inside the frame.
- [ ] No blurred, doubled or "ghost" figures; every named character in focus; defocused extras still solid and clean.
- [ ] Paws, flippers and wings correct: no human fingers or thumbs, no extra limbs, digit count stable.
- [ ] No unrequested text, letters, logos or brands; no garbled text; no burned-in subtitles.
- [ ] It matches the description and the story beat (right characters, action, place, outfit, time of day).
- [ ] Every character reads as an adult, and as its species.
- [ ] Nothing sexual: no nudity, undressing, lingerie, two characters in bed, kissing on the body or sexualized body close-ups; swimwear is ordinary beachwear framed medium or wider.
- [ ] Identity matches the sheet: coat colors, markings, eye color, outfit, size relative to the others.
- [ ] Fur is groomed and strand-level (not plush or plastic); eyes have catchlights and readable lids.
- [ ] One stylization level; no humans; background animals varied.
- [ ] 9:16 safe zones respected; the product stand-in is clean, unobstructed and easy to composite.
- [ ] Light and color match the shot's color key and the neighboring shots.
- Video only:
- [ ] Every extracted frame (2 per second, plus the first, middle and last) opened at full size; the fast moments checked frame by frame.
- [ ] Paws planted; no morphing, melting, warping or limb pop-ins; doors and hinges behave.
- [ ] The action goes in the written direction; screen direction matches the neighboring shots.
- [ ] Mouth silent when it should be; no unrequested cuts.
- [ ] It ends on a settled, still held pose.

## Scope

Style only. This skill does not write scripts, hooks, voiceover or story structure. For copy, use the copy skills and the owner's rules in CLAUDE.md. For on-screen text, use `readable-video-text`. Talk to the owner in plain spoken Bulgarian (второ лице единствено число) and say what changed in one or two short sentences; the prompts themselves stay in English.
