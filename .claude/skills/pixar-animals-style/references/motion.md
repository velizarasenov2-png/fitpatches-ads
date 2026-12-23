# Motion: acting, timing, gaits, faces, lip sync

Detailed rules behind the "Acting and motion" section of SKILL.md. Each rule has a prompt phrase where one helps and a source link. In image-to-video prompts, write only what visibly moves. The start frame already carries the look and the identity.

## 1. Species first

**Species-specific locomotion.** What works for one animal rarely works for another. Each cast member gets its own motion vocabulary, not a generic human walk.
Prompt: `moves with the real weight, rhythm and gait of an adult [species], not like a person in an animal costume`
Evidence: the head of animation: "when you find something that works for a giraffe, it's probably not going to work that well for mice or for an elephant." The supervising animator: "reference is the number one key."
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/

**Human emotion, animal timing.** The emotion reads as human. The timing, movement and expressions stay true to the species.
Prompt: `human-readable emotion, but animal timing and body mechanics`
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/

**Mine one signature behavior per species.** Find one real, specific behavior and build acting around it. The studio's example is Cape buffalo locking eyes and staring.
Prompt: `locks eyes and holds a steady, unblinking stare, then a slow, deliberate head swivel`
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/

**Head to the food.** Humans bring food to the mouth, and animals go to the food. That one detail made the moose feel animal.
Prompt: `lowers its head and muzzle to the cup to sip, instead of lifting the cup to its mouth`
Source: https://www.babysavers.com/animating-animals-interview-with-zootopias-renato-dos-anjos-and-chad-sellers/

**Two legs is a choice.** Background or non-hero animals move on all fours with working muscles. Rising onto two legs is a motivated acting beat. Fans love moments where upright characters drop to all fours.
Prompt: `drops onto all fours to scurry with real four-legged mechanics, then deliberately rises onto its hind legs to stand upright`
Source: https://www.awn.com/animationworld/ratatouille-pixar-style-bon-app-tit ; https://www.reddit.com/r/zootopia/comments/1vl12oz/every_shot_in_zootopia_and_2_where_animals_move_like/

**Real instincts interrupt the human acting.** A talking dog stays funny because real dog distractions ("SQUIRRELS!") break in.
Prompt: `mid-gesture it is distracted by a genuine animal instinct — ears perk, head snaps toward a sound — then recovers`
Source: https://bigshinyrobot.com/movies/interview-pete-doctor-and-bob-peterson-directors-of-up/

**Expected motion over strict biology.** A fish that was species-correct but did not wiggle its tail "didn't look believable", so a wiggle was added. Aim for believable caricature, not documentary.
Prompt: `appealing, slightly caricatured animal performance in a believable world, not documentary realism`
Source: https://www.awn.com/animationworld/finding-right-cg-water-and-fish-nemo

**Age and stiffness as hard limits.** An old man's head turned only 15-20 degrees without the torso, and his arms could not rise high. Limits like these make a performance specific.
Prompt: `stiff older body: turns the whole torso to look around, limited reach, very little loose overlap`
Source: https://bigshinyrobot.com/movies/interview-pete-doctor-and-bob-peterson-directors-of-up/

## 2. Ears, whiskers, tail

**Ears lead the turn.** Ears move one at a time and before the body: a sound turns one ear, then the head, then the torso.
Prompt: `one ear swivels toward the sound first, then the head turns, then the body follows`
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/

**Twitch rate shows alertness.** A faster nose or whisker twitch means high alert, and a slower one means calm.
Prompt: `nose and whiskers twitch fast in alarm, then slow down as it relaxes`
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/

**The tail balances and acts.** The fox lead leans slightly forward when walking to counterbalance his tail, and stands straight, "leaning on his tail like a third leg", when still. Viewers notice tails that are "bolted on" and only ride a physics sim.
Prompt: `the tail acts with the emotion and balances the body, curling and lifting expressively, never stiff or trailing lifelessly`
Source: https://www.reddit.com/r/zootopia/comments/jqvguf/i_love_the_way_that_nick_uses_his_ears_tail_and/ ; https://www.reddit.com/r/zootopia/comments/1tmkaqy/attention_nick_wildes_tail/

## 3. Weight, mass, soft tissue

**Mass changes timing.** Big animals start slowly, stop slowly and land with felt ground contact. Animators said seeing an elephant's mass in person changed how they animated it.
Prompt: `heavy, deliberate body weight: slow to start, slow to stop, each step lands with a felt thud`
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/ ; https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Fleshy overlap.** Bellies, blubber, jowls and loose skin move after the bone. It is the cheapest way to sell weight on the walrus and the bear.
Prompt: `belly, blubber and jowls jiggle a beat after each step and then settle`
Source: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Short fur does not wobble.** On short-furred or small characters, fur moves with the skin. Over-simulated bounce gave the rats a "Godzilla factor", so fur overlap was turned off. Long fur, plumes, tufts and tail tips get the secondary motion.
Prompt: `fur stays tight to the body with only subtle ripples; no wobbly, jelly-like fur bounce`
Source: https://www.awn.com/animationworld/ratatouille-pixar-style-bon-app-tit

**Contact squash.** Soft bodies deform where they touch things: a handshake squishes, a body leaning on a wall squishes, a grabbed saltshaker pushes into the body.
Prompt: `paw presses into the soft fur and the body squishes slightly where it leans on the counter`
Source: https://www.awn.com/animationworld/ratatouille-pixar-style-bon-app-tit

**Squash and stretch keep volume.**
Prompt: `squashes softly on landing and stretches on the jump, body volume stays constant, no rubbery distortion`
Source: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Describe weight, not more style.** Stiff AI motion is fixed by describing weight, acceleration and follow-through.
Prompt: `heavy body moves with real weight: slight anticipation before each move, the belly and cheek fur settle with overlapping follow-through, the tail trails a beat behind`
Source: https://www.reddit.com/r/Seedance_AI/comments/1yka40l/ ; https://www.reddit.com/r/blender/comments/qa3oor/

## 4. Principles that kill "AI floaty"

**Anticipation.** A small opposite move comes first: a crouch before the jump, a lean back before the lunge, a glance before the reach.
Prompt: `a small anticipation dip and lean back, then it springs forward`
Source: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Arcs.** Heads, paws, beaks and tails travel on arcs. Straight-line motion "loses any illusion of life".
Prompt: `head and paws travel in smooth curved arcs, never straight sliding lines`
Source: https://www.reddit.com/r/animation/comments/6k1ece/how_to_stop_floaty_animation/

**Ease in and out, with weight.**
Prompt: `snappy acceleration and a firm, eased stop; no floaty, underwater drift`
Source: https://www.reddit.com/r/animation/comments/6k1ece/how_to_stop_floaty_animation/

**Speed contrast.** AI video tends to keep "the exact same velocity" after a wind-up, so ask for a fast middle, slow ends and a still beat. A well-loved broad character moves either "quick enough just to see a glimpse, or slow enough to easily notice".
Prompt: `a quick, snappy move followed by a slow settle — strong contrast between fast and slow`
Source: https://www.reddit.com/r/animation/comments/1yoc8ir/the_real_reason_why_i_think_ai_animation_is_bad/ ; https://www.reddit.com/r/Pixar/comments/1tqk11n/i_love_the_way_ercole_visconti_is_animated/

**One clear intent per clip.** "What exactly is the character doing?" AI does "random pointless movements… you can feel no intent."
Prompt: `one single deliberate action with a clear motive, no random extra movements or expressions`
Source: https://www.reddit.com/r/animation/comments/1yraim7/why_does_my_posetopose_animation_still_feel/

**Offset body parts.** Parts never all start or stop together.
Prompt: `body parts move on slightly offset timing: shoulders lead, head follows, ears and tail trail behind`
Source: https://www.reddit.com/r/animation/comments/1yraim7/why_does_my_posetopose_animation_still_feel/

**Follow-through after the stop.** Tail, ears, feathers, crest and clothing keep moving, swing back and damp out.
Prompt: `after it stops, the tail, ears and feathers keep swinging for a moment and gently settle`
Source: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Secondary action around the big move.** During a dramatic move the face goes unnoticed, so put expression changes before and after it.
Prompt: `expression changes just before and right after the big move, not during it`
Source: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Hand-keyed crispness.** Feature acting is hand-keyed, with hard accents on stressed words. One studio's rat film carried a "100% Genuine Animation" stamp. Unpolished mocap reads floaty.
Prompt: `crisp, hand-keyed feature-animation timing with strong accents on the stressed words, no soft motion-capture drift`
Source: https://www.reddit.com/r/animation/comments/2l0d9r/why_does_so_much_games_animation_lookfloaty/ ; https://www.reddit.com/r/Pixar/comments/1x3addj/dyk_pixar_put_this_no_motion_capture_stamp_in_the/

## 5. Gaits and feet

**Planted paws, no sliding.** A paw rolls forward, pushes off, then lifts. Sliding and "floating" feet are the top quadruped critique and a common AI artifact.
Prompt: `paws plant firmly with real traction, no foot sliding; toes roll and push off on each step`
Source: https://www.reddit.com/r/animation/comments/1hoayob/i_animated_a_dog_what_stands_out_as_bad_or_not/ ; https://www.reddit.com/r/Animators/comments/1up74zj/bear_practice/

**Shoulders and hips work.** In a four-legged walk, the shoulder blades and hips rise and fall and the chest rotates with each leg, "like a tiger walking". If only the legs move, it reads as a toy or a lizard.
Prompt: `shoulder blades and hips rise and fall with every step, the spine gently twists, weight rocks side to side`
Source: https://www.reddit.com/r/animation/comments/1nwv1tq/whats_wrong_with_this_rat_walk_animation/

**Four-beat walk; bears pace.** At walking speed each leg lands at a different moment and the body rocks gently. Same-side legs should not lift together in a normal walk. At the next speed up, where most animals trot, bears, camels and giraffes naturally prefer the same-side "pace".
Prompt: `four-beat walk, legs land one at a time, body rocking gently side to side` / bear moving faster than a walk: `heavy rolling pace, same-side legs swinging together`
Source: https://www.animatornotebook.com/learn/quadrupeds-gaits

**The cat's spine coils.** Carnivores have a flexible trunk that coils and stretches in a bound. Small mammals keep their legs under the body with the head low and level. Wide-set legs read as a lizard. At speed, small mammals gallop rather than crawl.
Prompt: `legs tucked under the body, head low and level; when it runs the spine coils and stretches into a bounding gallop`
Source: https://www.animatornotebook.com/learn/quadrupeds-gaits ; https://www.reddit.com/r/animation/comments/1nwv1tq/whats_wrong_with_this_rat_walk_animation/

**Front legs are not dancers.** Over-expressive front legs make a quadruped look like it is dancing, and a leg held stiff for several frames reads as a glitch.
Source: https://www.reddit.com/r/animation/comments/1hoayob/i_animated_a_dog_what_stands_out_as_bad_or_not/ ; https://www.reddit.com/r/Animators/comments/1up74zj/bear_practice/

## 6. Faces and eyes

**Whole body agrees with the emotion.** Afraid means the whole pose pulls back. Angry means low and stiff, with hackles raised and the tail stiff and low.
Prompt: `the whole body agrees with the emotion: ears flatten, shoulders hunch, weight shifts back, tail tucks`
Source: https://www.reddit.com/r/animation/comments/1hoayob/i_animated_a_dog_what_stands_out_as_bad_or_not/

**Write emotion as physical behavior, slightly overstated.** "Surprised face" gives something flat. "Words like proud, sad, or nervous give the model nothing visible to render."
Prompt: `reacts with exaggerated surprise: ears snap back, brows shoot up, jaw drops open, then a slow guilty glance sideways`
Source: https://www.reddit.com/r/aitubers/comments/1s9n2ke/ ; https://runway.com/articles/seedance-2-0-prompt-guide

**Snap expressions.** Mouth shape and eyes change together, in a snap, not a slow morph.
Source: https://www.reddit.com/r/Pixar/comments/1nwfhy4/ever_noticed_some_expressions_ercole_makes_and/

**Eye darts.** Eyes pop instantly to the new direction with about a one-frame cushion. Eyes that sit still look dead, and eyes that drift look soft and floaty.
Prompt: `quick little eye darts as it thinks, eyes snapping instantly to each new point`
Source: https://www.animationapprentice.org/blog/how-to-animate-eye-darts.html

**Blink on head turns.** "We almost always blink when we turn our heads."
Prompt: `blinks naturally as it turns its head`
Source: https://escapestudiosanimation.blogspot.com/2020/10/why-animated-characters-need-to-blink.html

**Eyes-only acting.** The subtlest moments move only the eyes while the head stays put. Tiny secondary actions tie to emotion.
Prompt: `head stays still while only the eyes glance sideways, then return`
Source: https://www.reddit.com/r/Animators/comments/1x69xr3/this_movie_has_the_best_character_animation_ive_ever_seen/

**Restraint.** Viewers are tired of "constantly bobbing and dipping around, chewing every syllable" and "the constant smirking". Older films "had cartoonish expression, but also space to breathe". Push only some moments.
Prompt: `restrained natural acting, one clear reaction after a short held pause, no constant head-bobbing or smirking`
Source: https://www.reddit.com/r/ihatethissmug/comments/1y0nn7j/

How restraint and "push it broader" fit together: push the shape of each expression far enough to read through fur (look.md §4), but use few of them, with held pauses between.

## 7. Talking

**Keep muzzle mouths narrow.** Wide mouths expose the "vampire" teeth and look savage. Keep the corners tight and pinched.
Prompt: `small, tight mouth shapes with pinched corners while talking; no wide snarl, back teeth and fangs hidden`
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/

**Humanized front lips.** Give flexible lips at the front of the muzzle while the jaw stays animal. Viewers could read B/F/P/V off a fox's pursed lips.
Prompt: `flexible lips at the front of the muzzle visibly form the words — press, pucker and spread — while the jaw stays animal`
Source: https://www.awn.com/animationworld/finding-right-cg-water-and-fish-nemo ; https://www.reddit.com/r/zootopia/comments/64t0ud/impressive_mouth_movements/

**Lip sync restraint.** Do not articulate every syllable. Do the body acting first and layer the face on top.
Prompt: `relaxed, natural lip sync that hits only the key sounds; body acting leads, mouth follows`
Source: https://www.reddit.com/r/animation/comments/dgkvdq/what_are_some_common_mistakes_when_lip_syncing_an_animation/ ; https://www.reddit.com/r/animation/comments/17t5xmp/second_time_animating_lip_sync_critiques_much_appreciated/

**Gestures on the stressed words.** Animators take gesture habits from the voice session.
Prompt: `gestures and head nods land on the stressed words of the line`
Source: https://insidethemagic.net/2016/01/interview-zootopia-animation-team-members-explain-how-they-brought-the-movies-characters-to-life/

**The head moves with the speech rhythm.** A praised cat lip-sync uses a "head bobble" while talking, not just the jaw.
Source: https://www.reddit.com/r/animation/comments/1or7c4d/cat_lipsync_animation_for_a_map/

## 8. Flippers and wings

**Small, motivated gestures; the face carries it.** Characters without hands act mostly with the face and the body silhouette. When fins act as arms, the gesture should be "part of a physical act". Constant arm-like gesturing breaks the creature's physics.
Prompt: `small, motivated flipper or wing gestures as part of a physical action; the face carries the emotion`
Source: https://www.awn.com/animationworld/finding-right-cg-water-and-fish-nemo

**Birds act through feathers.** The funniest parts of birds come "from the reality of feathers — how they look when she's wet, when she's scared, when she's hungry". Bird anatomy is "pretty much a ball on a stick, covered in feathers".
Prompt: `feathers fluff up in alarm, then sleek down as it calms; quick bird-like head tilts`
Source: https://www.audubon.org/magazine/behind-scenes-look-pixars-new-short-film-piper

## 9. Holds, endings, background

**The moving hold.** A still pose stays alive with breathing, a micro head readjustment and a weight shift. Too much motion reads as floaty CG, and freezing is "instant death".
Prompt: `holds the pose but stays alive: soft breathing, a tiny weight shift, a slow blink`
Source: https://www.animationmentor.com/blog/why-all-animators-need-to-master-the-moving-hold/

**Overshoot and settle.** End by slightly overshooting the final pose, then easing back into a held key pose, with parts stopping on different frames. A slam to a stop looks "phony-baloney". It also gives a clean last frame to chain from.
Prompt: `overshoots the final pose slightly, eases back and settles into a clear, still held pose for the last second`
Source: https://www.animationmentor.com/blog/why-all-animators-need-to-master-the-moving-hold/

**Everything is always slightly moving.** Trees, leaves, vines and grass, like the fur, are always moving, at a chosen speed preset.
Prompt: `gentle breeze stirring the fur, whiskers and nearby leaves, subtle continuous secondary motion`
Source: https://www.fxguide.com/fxfeatured/the-fur-reaching-tech-of-zootopia/

**Living background characters.** Each does a small, specific, different action, even speaking real lines. A blurred background character's eyes, ears and mouth still twitch.
Prompt: `background animals each do a small, different, specific action, never identical loops`
Source: https://www.reddit.com/r/zootopia/comments/61aceq/wagging_detail_8_background_action/ ; https://www.reddit.com/r/zootopia/comments/jqvguf/i_love_the_way_that_nick_uses_his_ears_tail_and/

## 10. Writing motion for image-to-video

**Describe what the viewer can see.** "'Dynamic energy,' 'intense atmosphere,' 'epic movement' describe how you hope the viewer feels, and that gives the model nothing to animate." Treat the input image as the anchor and describe what changes.
Source: https://www.screenweaver.ai/blog/prompting-kling-guide

**Camera vs performance.** Use one main camera move per clip. If the camera moves a lot, the character moves little. For acting and dialogue, use a static camera.
Prompt: `static camera, medium shot, eye level`
Source: https://www.screenweaver.ai/blog/prompting-kling-guide

**Ordered beats for clips over about 5 s.** One action in one sentence over 12 s gives slow motion or a shot that "runs out of ideas".
Prompt: `beat 1: small anticipation; beat 2: the action; beat 3: tail and ears follow through; final second: settles into a still held pose`
Source: https://www.screenweaver.ai/blog/prompting-kling-guide

**Layered motion.** Foreground, subject and background each get their own motion, with the subject dominant. Micro-movements make a character feel alive without unstable motion.
Prompt: `steam drifts across the foreground, the bear's chest rises with a slow breath and his eyes track to the left, background leaves sway gently; the camera stays locked off`
Source: https://docs.seedance.tv/en/seedance-2-complete-prompting-guide

**Spell out direction.** If a clip plays the action backwards, write the start position, movement direction, action and final position.
Prompt: `starts standing at the left edge of frame, walks right toward the counter, stops, lifts the cup with both paws, ends facing the camera at center`
Source: https://www.reddit.com/r/generativeAI/comments/1vzowkc/

**Slow, deliberate, short.** A 4 s clip is more internally consistent than an 8 s one. Slow, controlled movement holds identity better than fast action.
Prompt: `slow, deliberate, controlled movement`
Source: https://www.reddit.com/r/KlingAI_Videos/comments/1sgiiu9/
