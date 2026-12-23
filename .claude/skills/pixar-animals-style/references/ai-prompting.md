# AI prompting: what works and what fails, per model

Distilled from Reddit threads and official or vendor guides. Every fragment here has been rewritten so it contains no studio, film or character names. Where a source prompt used a studio word, it is replaced with craft terms. kie.ai and Higgsfield are access routes to the same models, so the rules are per model. Check the route's own field names (negative prompt, start or end frame, reference slots) before you send anything.

## 1. Rules that hold for every model

**Never name a studio or film. Describe the medium.** Nano Banana Pro now refuses to generate Disney characters. Seedance rejects references that resemble existing characters. When a studio word fails, users fall back to a generic big-budget phrase.
Working fragments:
- `stylized feature-film 3D animation feel, rounded expressive silhouettes, painterly fantasy environments, clean readable forms, soft cinematic lighting, colorful atmospheric depth, polished animated-film finish`
- `Expressive feature-animation energy with cinematic staging, strong silhouette readability, emotional body language`
- `modern big-budget 3D CGI animated feature film still`
We drop "family" from these fragments: it pulls toward child-cute proportions.
Threads: https://www.reddit.com/r/seedance2pro/comments/1th6866/ ; https://www.reddit.com/r/KlingAI_Videos/comments/1qiqu9l/ ; https://www.reddit.com/r/GeminiAI/comments/1qqlp5e/

**Use tactile rendering terms, not buzzword soup.** Put the subject first, then the rendering vocabulary. (For Nano Banana start frames, put the art direction first instead; see §2.)
Working fragment: `[subject details], 3D CGI stylized animation, expressive exaggerated proportions, warm volumetric lighting, soft subsurface scattering, rich tactile textures, cinematic framing`
Thread: https://www.reddit.com/r/generativeAI/comments/1x3nd7w/

**Material words make the convincing parts.** Subsurface glow, individual strands and knit or denim texture show up clearly in the outputs.
Working fragment: `stylized proportions with realistic subsurface scattering giving a warm soft glow, individually rendered fur strands with soft highlights, tactile clothing with rich fabric texture like cozy knitted wool or structured denim, softly blurred cinematic background, warm three-point lighting, subtle bokeh`
Fails: the same prompt's "large emotive eyes" gave every subject the same oversized blue-eyed stock face.
Thread: https://www.reddit.com/r/NomiAI/comments/1un6qpm/

**Describe craft properties and small imperfections, not the label.** A bare style label gets a modern "recreation". Naming the exact materials and flaws of the medium gets the real thing.
Working fragment: `groomed fur with soft clumping and a few flyaway hairs, slightly damp matte nose leather, soft ambient occlusion in fur creases, gentle rim light separating the silhouette`
Thread: https://www.reddit.com/r/Seedance_AI/comments/1ukf0as/

**Shape language is what separates "3D render" from "feature film".** Say what each shape communicates.
Working fragment: `strong caricatured shape language: massive rounded shoulders and a heavy pear-shaped body that read clearly in silhouette, exaggerated but appealing proportions`
Thread: https://www.reddit.com/r/generativeAI/comments/1u6bgzh/

**Detail tags cause the plastic look.** "Highly detailed", "8k", "masterpiece" and "best quality" push toward a glossy, over-rendered finish. In Kling, keyword lists like "4k, masterpiece" give clips that look pretty but frozen. "Matte", "dry" and "soft" pull the finish back.
Working fragment: `soft matte surfaces, gentle highlights only on eyes and nose, no glossy plastic sheen`
Threads: https://www.reddit.com/r/StableDiffusion/comments/1xzdiis/ ; https://www.glbgpt.com/resources/kling-3-0-prompt-guide-for-better-ai-videos/

**Softness carries the look; over-sharpening cheapens it.** A commenter on the same post: "2022 called. They want their prompts back". A plain "[studio]-style" label is stale.
Working fragment: `smooth soft shading, subtle surface detail, no over-sharpened texture`
Thread: https://www.reddit.com/r/HiggsfieldAI/comments/1qhjcib/

**The viral "chubby animal" template makes babies.** "A chubby [ANIMAL]… short legs and a large round belly… lively eyes" reliably gives cubs with oversized glassy eyes and felt fur. For adults, spell out adult anatomy.
Working fragment: `fully adult animal with mature proportions: eyes moderate in size relative to the skull, longer muzzle, defined brow ridge and cheek mass, heavy grounded posture, middle-aged demeanor`
Thread: https://www.reddit.com/r/aicuriosity/comments/1oyafag/

**Avoid the default "AI cartoon" face.** Audiences call it uncanny: "one safe artstyle, which is what AI generated works (badly reference)".
Working fragment: `expressive eyes with clearly readable eyelids and brows, asymmetrical expression, specific personality in the face`
Threads: https://www.reddit.com/r/FuckAI/comments/1e10ngh/ ; https://www.reddit.com/r/animation/comments/1e8hfbp/why_do_people_find_disney_pixar_faces_so_annoying/

**Ask for original designs.** This keeps the cast ours and avoids rejections. Break any "iconic" look into neutral visual traits.
Working fragment: `original character design with a new silhouette and distinct facial features, no resemblance to any existing animated film character`
Threads: https://www.reddit.com/r/Seedance_AI/comments/1u3mnwv/ ; https://www.reddit.com/r/generativeAI/comments/1se1e69/

**Close every prompt against text.** Models add subtitles, logos and watermarks unasked.
Working fragment: `No text, no letters, no logos, no watermarks anywhere in the image.`
Threads: https://www.reddit.com/r/PromptEngineering/comments/1pid4cs/ ; https://runway.com/articles/seedance-2-0-prompt-guide

**Never go text-to-video.** Lock a still first, then animate it.
Thread: https://www.reddit.com/r/generativeAI/comments/1x3nd7w/

## 2. Nano Banana / Nano Banana Pro (character sheets, start frames, edits)

**Use Pro for this look.** With the same prompt, Pro reads as stylized animation with a clear focus on the main character, and Nano Banana 2 leans realistic and cinematic. Both outputs put human patrons at the tables behind the panther (Nano Banana 2 also adds a human bassist), because the prompt never said the crowd was animals. If you must use 2, push the stylization words harder. With either model, state that every background character is an animal.
Thread: https://www.reddit.com/r/Bard/comments/1rgyu24/

**Put the art direction before the character.** Leading with the character makes the model default to semi-realistic rendering.
Working fragment: `A frame from a stylized 3D animated feature film:` followed by the style block, then the character.
Thread: https://www.reddit.com/r/aitubers/comments/1s9n2ke/

**Write narrative sentences, not keyword lists.** Cover subject, composition, action, location and style. Use camera terms for composition.
Sources: https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/ ; https://www.reddit.com/r/PromptEngineering/comments/1pid4cs/

**Use semantic negatives.** Describe the wanted scene positively instead of "no X".
Working fragment: `a quiet, empty kitchen at dawn with no other characters in it`
Source: https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/

**Edits: name only the change.** When features drift after many edits, or a long chat starts "bleeding", start a new conversation with the full description and the references.
Working fragment: `Using the provided image, change only the [element]. Keep the character's design, proportions, fur colors and markings, lighting and framing exactly the same.`
Sources: https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/ ; https://www.reddit.com/r/aitubers/comments/1s9n2ke/

**Character turnaround sheet.**
Working fragment: `Professional character reference sheet based strictly on the uploaded image, matching its exact stylized 3D animated rendering. Top row: four full-body views (front, left profile, right profile, back). Bottom row: three close-up portraits (front, left profile, right profile). Relaxed A-pose, consistent scale, identical lighting in every panel, clean neutral plain background, no text overlays.`
Fails: the original tutorial's photographic camera line. Users said it made results look like hyper-real CGI, so leave it out.
Thread: https://www.reddit.com/r/grok/comments/1shusnl/

**Sheet background and outfits.** Use a neutral mid-gray background with flat light: white brightens later generations and black darkens them. Make a new sheet for every outfit change, and stop describing the character once it is referenced. One summary of 20 tutorials also removes the head from the full-body panel so the face has one source of truth.
Working fragment: `neutral mid-gray seamless background, flat even lighting`
Thread: https://www.reddit.com/r/aivideos/comments/1wptc62/

**Keep 2D words out.** Google's own example shows "bold, clean outlines, simple cel-shading" turning an animal into flat sticker art.
Source: https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/

**Start and end frames from Pro, animated in Veo.** One creator made start and end frames per scene in Nano Banana Pro, then animated each scene in Veo 3.1 and stitched them, with 3-4 attempts per scene. Commenters wanted better continuity between scenes and no brand placement.
Thread: https://www.reddit.com/r/GoogleGeminiAI/comments/1r53kmt/

## 3. Kling (image-to-video, Elements)

**Keep it to 20-50 words, written as a motion controller.** With a reference image the style is already locked, so the text gives camera, then action, then atmosphere.
Source: https://www.glbgpt.com/resources/kling-3-0-prompt-guide-for-better-ai-videos/

**Fill the negative box.**
Working fragment: `melting background, warped face, extra fingers, jittery camera, extra limbs, human hands, morphing, subtitles, watermark`
(The guide's list is the first four items; extra limbs, human hands, morphing, subtitles and watermark are our additions.)
Source: https://www.glbgpt.com/resources/kling-3-0-prompt-guide-for-better-ai-videos/

**Avoid contradictory framing.** Do not ask for an extreme close-up that also shows the full body and shoes.
Source: https://www.glbgpt.com/resources/kling-3-0-prompt-guide-for-better-ai-videos/

**One camera move, visible motion, ordered beats.** Mood words give the model nothing to animate. Several camera moves in one shot are unstable. Write long clips as ordered visible beats.
Source: https://www.screenweaver.ai/blog/prompting-kling-guide

**Cartoon mode.** Kling 2.6 and 3.0 switch into cartoon-style motion when the start frame reads as a 3D render. That suits our cast, so make start frames clearly stylized, not semi-real.
Thread: https://www.reddit.com/r/KLING/comments/1uuuy20/

**Start and end frames must share perspective.** A mismatched end frame warps the interpolation. Make the end frame by editing the start frame in Nano Banana.
Thread: https://www.reddit.com/r/KLING/comments/1trubmk/

**Cast size and Elements.** About 3 interacting characters per 5-10 s segment is the practical maximum. Register each character as an Element (bound subject, up to 4 images) and call it with `@name`. Keep the character prompt free of fluff. Make every keyframe the same aspect ratio (the thread used 16:9; we use 9:16 throughout). "Kling's Elements system is genuinely the best I've used for holding a face across different poses."
Threads: https://www.reddit.com/r/KlingAI_Videos/comments/1qiqu9l/ ; https://www.reddit.com/r/generativeAI/comments/1u0h69o/

**Mouth control.** Long "mouth must stay closed" lists fail in Kling 3.0. Short statements work better across models, and Seedance 2 obeys them better than Kling.
Working fragment: `He is silent, mouth gently closed, no talking or dialogue.`
Thread: https://www.reddit.com/r/KLING/comments/1teavl4/

**Newer versions improvise.** Kling 4.5 added its own cut and comedic beat to a chef-and-cat gag. Animal comedy works, but check for beats you did not write.
Thread: https://www.reddit.com/r/aivideomaking/comments/1ykrij8/

**Locked blocks and short clips.** Paste a locked block per character into every generation, without paraphrase (for us that means every image prompt; in image-to-video the start frame carries the identity, so motion prompts use role labels only, see SKILL.md hard rule 7). A 4 s clip is more consistent than an 8 s one. Slow, deliberate motion holds identity. Use a still from the last generation as the next reference, and color-match in assembly.
Thread: https://www.reddit.com/r/KlingAI_Videos/comments/1sgiiu9/

## 4. Veo (image-to-video)

**Quotes and apostrophes can trigger subtitles.** Users report that quotation marks and apostrophes in the prompt can make Veo burn in garbled subtitles. Removing them is the top fix in the thread, but the original poster still got subtitles after removing the quotes, so also end with the no-subtitles line and check every take. Write "they will", not "they'll". Spoken lines go after a colon, without quotes (see the `readable-video-text` skill).
Working fragment: `No subtitles, no captions, no on-screen text.`
Thread: https://www.reddit.com/r/Bard/comments/1kvwn02/

**Compact style line, one action per clip.** The working prompt (Veo 3.1 Lite, 9:16, 8 s) ended with the style line below. "One action per clip keeps the motion clean." Its subject line ("a cute round-faced cartoon fox") uses child cues; for our adults, swap in adult anatomy words.
Working fragment: `Slow push-in, low angle, vertical 9:16 framing. High-quality 3D animated film look, soft cinematic lighting, vibrant saturated colors.`
Thread: https://www.reddit.com/r/VEO3/comments/1yjyqcy/

**Fine timed acting gets ignored.** A timed eye-dart prompt on a reference image gave "the hero kind of blandly looking forward". Replies: users report that Ingredients-to-video ran on an older model, so give Veo a good first frame instead. Others suggest JSON prompts, and "A good take is better than a excellent take after three days trying."
Thread: https://www.reddit.com/r/VEO3/comments/1n66xkn/

**JSON with a fixed description.** Put a `character_description` field, pasted verbatim, in every scene. Generate 2-3 variations per clip and choose by face, clothing, lighting and motion continuity.
Thread: https://www.reddit.com/r/VEO3/comments/1p0slkg/

**No readable text.** Text rendering stays unreliable even with emphasis tricks.
Thread: https://www.reddit.com/r/VEO3/comments/1mfihtc/

**Lock the style first.** A first Veo cartoon needed 20+ generations for fights, and viewers flagged an inconsistent art style across shots.
Thread: https://www.reddit.com/r/VEO3/comments/1q9w0vh/

## 5. Seedance (reference-to-video, image-to-video)

**Preserve the medium explicitly.** For illustration, animation or 3D input, say so, or it drifts into another style.
Working fragment: `Animate while fully preserving the stylized 3D animated-film look of the reference: same character design, proportions, fur grooming, materials and color palette. Do not make it photorealistic.`
Sources: https://docs.seedance.tv/en/seedance-2-complete-prompting-guide ; https://runway.com/articles/seedance-2-0-prompt-guide

**Bind each reference to a named role and list what to preserve.**
Working fragment: `Reference image 1 = the walrus; preserve his stylized face, eye shape, whisker pads, tusks and outfit. Feature-quality 3D animation, soft ambient occlusion, expressive cartoon physics, stable character faces throughout. No captions. No background music.`
Thread: https://www.reddit.com/r/Seedance_AI/comments/1vi3miq/

**Define once by 2-3 fixed features and reuse the label.** A close-up headshot plus a separate full-body image works better than one mixed reference, and better than a multi-view sheet, which "the model can read as several different people".
Working fragment: `Define the adult tabby cat with amber eyes and a notched left ear in @Image1 as the cat.`
Source: https://runway.com/articles/seedance-2-0-prompt-guide

**Layered motion and micro-movements.** Give foreground, midground and background their own motion. Keywords from the official guide: "barely perceptible", "micro-expression shift", "eyes slowly tracking", "breath visible", "locked off", "slow push-in".
Working fragment: `steam drifts across the foreground, the bear's chest rises with a slow breath and his eyes track to the left, background leaves sway gently; the camera stays locked off`
Source: https://docs.seedance.tv/en/seedance-2-complete-prompting-guide

**One movement type per shot.** "Asking for push, pull, pan, and tilt at once increases image instability." Emotion words give nothing to render, so write behavior.
Source: https://runway.com/articles/seedance-2-0-prompt-guide

**A master style anchor at the top, role-only shot lines.** Write the style block once. Shot prompts carry only action, camera and light and refer to characters by role. Lighting may change per scene inside the locked style. Re-describing appearance per shot causes drift. This applies inside one multi-shot generation. When each clip is a separate generation, repeat the same anchor word for word in every clip (see section 7).
Original anchor: `3D animation, cinematic lighting, rich saturated colors, 4K, consistent character design throughout, no subtitles, no watermarks`. Use it without "4K" (detail tags, §1), and set saturation per beat from the color key.
Thread: https://www.reddit.com/r/Seedance_AI/comments/1tvc2jb/

**Storyboard-to-video.** Tell it not to show the sheet, or it animates the sheet itself. Give each panel at least 2 s, use no more than 6 panels per 15 s, and give the hardest action more time.
Working fragment: `@Image1 is a storyboard. Turn it into one continuous animated shot that follows the panels in order, full frame, without showing the storyboard sheet, the panel borders or the panel numbers. Keep every character exactly as designed in the storyboard. No subtitles, no on-screen text.`
Thread: https://www.reddit.com/r/Seedance_AI/comments/1xj86pq/

**Combined board.** One board (a sheet with front, side, 3/4, expressions and color swatches on top, an 8-panel storyboard below) can be the only reference. It explicitly asks for new silhouettes with no resemblance to existing films. Close-ups carry emotion, with one wide payoff.
Thread: https://www.reddit.com/r/Seedance_AI/comments/1u3mnwv/

**Outfit details hold better.** Seedance 2 kept small outfit details on sheets better than Nano Banana Pro or GPT Image did. For 3/4 and profile views, tell the character not to look into the camera.
Thread: https://www.reddit.com/r/Seedance_AI/comments/1tp8vbi/

**Strict on faces and IP.** "Anything that looks too close to a real person or existing character seems to get blocked", sometimes even original cartoons. Describe looks abstractly and keep designs clearly original.
Threads: https://www.reddit.com/r/generativeAI/comments/1se1e69/ ; https://www.reddit.com/r/Seedance_AI/comments/1u3mnwv/

**Motion fixes.** For stiff, cartoony motion, describe weight, acceleration and follow-through rather than more style adjectives.
Working fragment: `heavy body moves with real weight: slight anticipation before each move, the belly and cheek fur settle with overlapping follow-through, the tail trails a beat behind`
Thread: https://www.reddit.com/r/Seedance_AI/comments/1yka40l/

## 6. Failure modes and fixes (all models)

| Failure | Fix | Thread |
|---|---|---|
| Human thumbs or fingers on cat paws | Describe paw anatomy: `round cat paws with soft toe beans and retractable claws, no thumbs, no human fingers; holds objects by pressing them between both paws`. Keep paws out of sticky contact. | https://www.reddit.com/r/GoogleGeminiAI/comments/1qk9fcx/ |
| Model draws the finished object instead of the action | Use a job noun and describe props by shape: `a brown bear baker tossing a large disc-shaped dough into the air` | https://www.reddit.com/r/StableDiffusion/comments/18ws3aw/ |
| Human extras around the animal lead | `every background character is an anthropomorphic animal, no humans anywhere in frame` | https://www.reddit.com/r/Bard/comments/1rgyu24/ |
| A third arm or weird motion in long clips | Split into 4-5 s beats with clean first and last keyframes; test the gag as stills first | https://www.reddit.com/r/generativeAI/comments/1x6mw2p/ |
| Identity drift falls off a cliff after extensions | Do not extend; generate each clip fresh from the same approved reference | https://www.reddit.com/r/generativeAI/comments/1u0h69o/ |
| Re-describing the face makes a new character | In the video prompt, write only motion: `the cat turns its head toward the window and blinks slowly; locked-off medium shot` | https://www.reddit.com/r/generativeAI/comments/1u0h69o/ |
| Soft reference amplifies face drift | Sharpen or upscale the reference first | https://www.reddit.com/r/generativeAI/comments/1u0h69o/ |
| Action plays backwards | Write start position, then direction, then action, then final position; pair the character sheet with a location and props sheet | https://www.reddit.com/r/generativeAI/comments/1vzowkc/ |
| Doors and hinges reverse or change | Avoid door beats in key shots, or cut around them | https://www.reddit.com/r/Seedance_AI/comments/1xj86pq/ |
| Drift between clips | Use short clips (3-5 s), slow deliberate motion, a still from the last clip as reference, and color-match in the edit | https://www.reddit.com/r/KlingAI_Videos/comments/1sgiiu9/ |
| Inconsistent art style across shots | Lock the style as stills before animating | https://www.reddit.com/r/VEO3/comments/1q9w0vh/ |
| Unwanted burned-in subtitles | No quotes or apostrophes, end with the no-subtitles line, fill the negative field | https://www.reddit.com/r/Bard/comments/1kvwn02/ |

## 7. Workflow and cost

- Do not search for the idea inside the video model. Lock the look with a character sheet plus 2-3 style stills, storyboard every shot as a still, animate only approved frames in short low-res drafts, and upscale only the finals. Expect many rejected takes. Thread: https://www.reddit.com/r/aivideomaking/comments/1ymvehn/
- Generate 2-3 takes per clip and pick by face match, clothing match and lighting continuity. Thread: https://www.reddit.com/r/VEO3/comments/1p0slkg/
- Use verbatim descriptor strings, write expressions as director notes (overstated a little), split lip sync from the visual step, and give every 3-4 s clip its own full style anchor. Thread: https://www.reddit.com/r/aitubers/comments/1s9n2ke/
- One studio-style animal trailer workflow: extract the subject, stylize it in Nano Banana Pro or Kling Image O1, build a 4-view sheet, name the Elements, keep at most 3 characters per 5-10 s, and use start and end frames. Thread: https://www.reddit.com/r/KlingAI_Videos/comments/1qiqu9l/
- Stylized original characters are easier to keep consistent and less likely to be blocked than near-real ones. Thread: https://www.reddit.com/r/generativeAI/comments/1u0h69o/
- Motion vocabulary from an animator's critique of a feature-style test: weight, inertia, squash and stretch, anticipation, torso bounce, more light on the character than on the background, and softer exaggerated features instead of a "brick face". Thread: https://www.reddit.com/r/blender/comments/qa3oor/
