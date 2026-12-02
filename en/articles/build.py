# -*- coding: utf-8 -*-
"""
tcm-toolbox English article generator
Usage: python3 en/articles/build.py
Output: en/articles/<slug>.html, en/articles/index.html, sitemap-fragment.xml
"""
import os, json

EN_SITE = "https://tizhi.cloudworkflowdone.com/en/articles/"
QUIZ_REL = "../index.html"  # /en/index.html

# ---------------- content ----------------
ARTICLES = [
{
"slug":"yang-deficiency",
"title":"Yang Deficiency in TCM: Why You're Always Cold (And How to Warm Up)",
"desc":"Always cold, icy hands and feet, loose stools after cold food? That's Yang Deficiency in TCM. Simple, practical tips: sun, ginger, warm foods, foot soaks.",
"kw":"yang deficiency, always cold, tcm body type, cold hands and feet",
"h1":"Yang Deficiency: The Always-Cold Type",
"tagline":"Your inner fire is running low. Here's how to refuel it.",
"lead":"In Traditional Chinese Medicine, Yang is your body's inner fire — the warmth and energy that power everything. When it's low (Yang Deficiency), you feel it first in your hands and feet: always cold, always layered, always the first to complain about the air conditioning.",
"check":["My hands and feet are often cold","I wear more layers than everyone else","Cold drinks or icy food upset my stomach","I often have loose stools","(For women) period pain and a cold lower belly","I prefer summer and dread winter"],
"why":["Partly constitution: some people are simply born with a smaller inner fire.",
"Mostly habit: years of iced drinks, raw food diets, air conditioning and late nights slowly drain the fire.",
"Picture a pilot light that keeps getting smaller. The goal isn't a bonfire overnight — it's feeding the flame gently, every day."],
"plan":{
"Eat":["Warming foods are your friends: ginger, lamb, longan, chives, cinnamon","Ginger tea in the morning is the classic move","Cut back on iced drinks, ice cream and giant raw salads"],
"Move":["Get morning sunlight on your back for 15 minutes — free, and surprisingly effective","Gentle exercise like walking or Baduanjin; movement creates warmth","Don't sweat buckets — heavy sweating drains Yang further"],
"Sleep":["Be in bed before 11 pm; late nights burn Yang like nothing else","Soak your feet in hot water for 15 minutes before bed","In summer, don't let the AC blast straight at your back and belly"],
"Avoid":["Iced everything — your stomach pays the bill","Crash diets built on raw, cold foods","Self-prescribing 'boosting' supplements; wrong direction makes it worse"]},
"faq":[
["Why am I cold even in summer?","Air conditioning makes it obvious, but feeling cold indoors while others are fine is a strong signal of low inner fire. Interestingly, summer is the best season to rebuild Yang — more sun, more natural warmth to work with."],
["Can I just take tonics or supplements?","Not blindly. In TCM, tonics must match your pattern. If you're actually Yin Deficient (hot, dry, restless), warming tonics will make you feel worse. Confirm your type first."],
["How long until I feel warmer?","Weeks, not days. Foot soaks and ginger tea help within days; the deeper change comes from months of warm food, early sleep and daily movement."]
]}
,
{
"slug":"yin-deficiency",
"title":"Yin Deficiency in TCM: Hot Palms, Dry Skin, Restless Nights",
"desc":"Hot palms and soles, dry mouth and skin, trouble sleeping? That's Yin Deficiency. Learn why cooling herbal tea makes it worse — and what actually helps.",
"kw":"yin deficiency, hot palms and soles, night sweats, tcm body type, dry skin",
"h1":"Yin Deficiency: The Overheated & Dry Type",
"tagline":"Your body is running low on fluids — and no, herbal tea won't fix it.",
"lead":"Think of Yin as your body's coolant and moisture reserve. When it runs low, heat feels 'relative': your palms and soles heat up, your face flushes, your mouth and throat feel dry, and sleep becomes restless. The trap? People mistake this for 'internal heat' and chug cooling herbal tea — which suppresses the symptom while draining the system further.",
"check":["My palms and soles often feel hot, or my face flushes","My mouth and throat feel dry; I always want water","My skin is dry, my lips chap easily","I have trouble sleeping or feel restless at night","My stools tend to be dry","I feel worse after spicy food or a bad night's sleep"],
"why":["Late nights are the #1 killer of Yin — the deepest restoration happens before midnight, and skipping it burns fluid you can't easily replace.","Spicy, fried and grilled food all 'pull moisture' out of you.","Chronic stress and overthinking also consume Yin quietly — the more anxious you are, the drier you get."],
"plan":{
"Eat":["Moistening foods: snow fungus soup, lily bulb, pear, duck, black sesame","Steam, boil, stew — favor gentle cooking over frying and grilling","Pause the spicy-BBQ-fried trio for a month and feel the difference"],
"Move":["Choose gentle exercise: walking, tai chi, stretching","Avoid heavy sweating workouts — sweat is considered a fluid in TCM","Skip midday sun workouts in summer"],
"Sleep":["In bed by 10:30–11:00 pm — this single habit beats any food therapy","Screens off an hour before bed; doomscrolling heats the mind","Keep your bedroom cool and slightly humid in winter"],
"Avoid":["Cooling herbal tea as a 'fix' — it treats the wrong problem","Hotpot + beer + late night combos (the worst trio for Yin)","Dry heated rooms without a humidifier"]},
"faq":[
["Is Yin Deficiency the same as 'internal heat'?","No. Real heat (excess) is cleansed by cooling herbs. Yin Deficiency is 'empty heat' — the fire only feels strong because the water is low. Add moisture, don't purge fire. This is why herbal tea often makes these people feel more tired and cold."],
["Why do symptoms spike in autumn and winter?","Dry seasons add external dryness to internal dryness. It's the time to double down on moistening foods and bedroom humidity."],
["Is ejiao (donkey-hide gelatin) good for me?","It's a classic Yin-nourishing food, and can suit this type — but confirm your type first (quiz below), ideally with a practitioner before spending money."]
]}
,
{
"slug":"qi-deficiency",
"title":"Qi Deficiency: The 'Low Battery' Body Type in TCM",
"desc":"Always tired, weak voice, sweating and panting after light effort, catching every cold? That's Qi Deficiency. Here's the gentle way to recharge.",
"kw":"qi deficiency, always tired, low energy, tcm body type, weak immune system",
"h1":"Qi Deficiency: The Low-Battery Type",
"tagline":"You're not lazy — you're running at 20% power all day.",
"lead":"Qi is your body's usable energy. When it's deficient, everything feels heavier: talking takes effort, stairs wind you, you sweat from tasks others barely notice, and you're the first to catch every bug going around. The mistake? Either pushing harder (and crashing) or resting completely (and feeling worse).",
"check":["I tire easily, even after resting","My voice is weak and I don't feel like talking","I sweat and get short of breath after light activity","I catch colds more often than others","I feel sleepy after meals","My tongue has teeth marks on the edges"],
"why":["Root cause is usually digestion: in TCM the spleen/stomach system is your energy factory, and a weak factory means low output everywhere.","Three drain patterns: late nights, sitting all day, and overthinking (worry is literally described as 'killing Qi' in the classics).","Some people arrive here after illness, overtraining, or childbirth recovery that was rushed."],
"plan":{
"Eat":["Qi-building staples: Chinese yam, millet congee, pumpkin, red dates","Huang qi (astragalus) soups are the classic — but check with a practitioner before using herbs","Stop at 70% full; overeating strains the factory","Warm, cooked foods over cold and raw"],
"Move":["Gentle and regular beats intense and rare: daily 20–30 min walks","Baduanjin (eight-piece brocade) is ideal — low intensity, high return","Rule of thumb: exercise should leave you refreshed, not wrecked"],
"Sleep":["Sleep is the #1 Qi therapy. Nothing on this list works without it","A 20-minute lunchtime nap pays off disproportionately for this type"],
"Avoid":["Crash fitness programs — three hard days, then five days sick","Heavy 'energy' supplements on a exhausted body ('empty vessel can't be filled')","Feeding anxiety feeds: doomscrolling counts as overthinking"]},
"faq":[
["Should I exercise more or rest more?","Both, gently. Mild daily movement plus earlier nights. Only rest makes Qi stagnate; only exercise without sleep drains it further."],
["How is this different from just being 'unhealthy'?","Chronic fatigue deserves real screening first — thyroid, anemia, blood sugar. If those come back normal and you still fit this profile, constitution work is the right frame."],
["How long does recovery take?","Think in months — three as a baseline. Sleep + food + gentle movement, then reassess."]
]}
,
{
"slug":"phlegm-damp",
"title":"Phlegm-Damp Body Type: Why You Feel Heavy All the Time",
"desc":"Heavy body, soft belly, oily skin, lots of phlegm? That's Phlegm-Damp in TCM. Why 'eating less' doesn't work — and what does.",
"kw":"phlegm damp, dampness tcm, feel heavy, weight gain, tcm body type",
"h1":"Phlegm-Damp: The Damp & Heavy Type",
"tagline":"Not eating too much — metabolizing too slowly.",
"lead":"In TCM, 'Dampness' is metabolic sludge: what your body can't process and transport, it stores. The result is the classic profile — a heavy, sluggish body, a soft belly, oily skin, sticky mouth and constant phlegm. People with this type often say they 'gain weight just by drinking water'. The truth is subtler: their processing power (the Spleen, in TCM terms) is underpowered.",
"check":["My body feels heavy and sluggish, like wearing a wet towel","My belly is soft and plump","My forehead or face is oily","My mouth often feels sticky; I have lots of phlegm","A thick, greasy tongue coating","I feel sleepy after meals, especially dinner"],
"why":["The engine is weak: a sluggish Spleen can't transport fluids and food residue, so it accumulates as Damp.","Three accelerants: sugar and fried food, cold drinks, and late heavy dinners.","Sedentary life closes the loop: no sweat, no movement, no burning of damp — the heavier you feel, the less you move."],
"plan":{
"Eat":["First cut: sugar, desserts, fried food, iced drinks — dampness loves them","Helpful foods: coix seed (job's tears) and red bean soup, winter melon, dried tangerine peel (chenpi) tea","Dinner early and light; no eating within 3 hours of bed","70% full, always — an overworked Spleen makes more damp"],
"Move":["Brisk walking 30 minutes a day, to the point of light sweat — sweating is dampness's exit door","If you're heavier, start with walking and Baduanjin, not running","Stand up every hour; sitting is a dampness factory"],
"Sleep":["Enough sleep — poor sleep increases sugar cravings and slows metabolism","Avoid eating late at night, the single most damp-forming habit"],
"Avoid":["'Starvation dieting' — you lose muscle and water, keep the damp, rebound fast","Ice-cold drinks (they weaken the Spleen's fire further)","High-sugar 'health' smoothies and milk tea"]},
"faq":[
["Why is weight loss so slow for this type?","Because the body must first clear accumulated dampness and rebuild its processing power before weight moves. Early on, you'll feel 'lighter and looser' before the scale changes — that's the right direction."],
["Is red bean and coix seed water a fat-burner?","No — it helps the body drain water, not burn fat. It supports the process; the process is still diet + movement."],
["Do I need to starve?","Absolutely not. The goal is 'no sugar-fried-cold + 70% full + early light dinner'. Starving weakens digestion and makes dampness worse."]
]}
,
{
"slug":"damp-heat",
"title":"Damp-Heat in TCM: Oily Skin, Breakouts and That Bitter Taste",
"desc":"Oily shiny face, easy breakouts, bitter taste, sticky stools? That's Damp-Heat. The hotpot-BBQ-cold-beer combo is the first thing to go.",
"kw":"damp heat, oily skin, breakouts, bitter taste in mouth, tcm body type",
"h1":"Damp-Heat: The Oily & Inflamed Type",
"tagline":"Dampness and heat, tangled together like a steam room.",
"lead":"When Dampness (metabolic sludge) and Heat (inflammatory fire) combine, you get the steam-room constitution: oily shiny skin, pimples that keep coming back, a bitter taste in the morning, sticky stools that are hard to flush. It's the most 'visible' body type — it shows on your face.",
"check":["My face or nose looks oily and shiny","I get pimples or breakouts easily","My mouth tastes bitter or has an odor","My stools are sticky and hard to flush","My urine is dark yellow","I feel worse after alcohol, BBQ or hotpot"],
"why":["Built mostly by diet: the hotpot–BBQ–fried–alcohol pipeline, repeated weekly, manufactures damp and heat faster than the body can clear them.","Late nights fan the fire: liver-fire rises, and next morning your face reports it.","Heat needs an exit. If you never sweat, never move, and eat late, it stewss inside."],
"plan":{
"Eat":["Cooling and draining foods: mung beans, bitter melon, winter melon, lotus seeds, celery","Cook lighter: steamed and boiled over fried and grilled","Cut alcohol hard — it's liquid heat and damp in one glass"],
"Move":["Sweat 3–4 times a week: jogging, badminton, brisk walking","But no chugging ice water right after — rest, then sip warm water","Morning workouts double as sweat therapy for the skin"],
"Sleep":["Before 11 pm. For this type the skin is the report card for sleep","Late nights + BBQ is the fastest way to wake up with new pimples"],
"Avoid":["The hotpot–BBQ–cold beer trio","Using cooling herbal tea to 'purge' — overdoing cold damages the Spleen and creates more damp","Heavy creams on inflamed skin before fixing the inside"]},
"faq":[
["Can I ever eat hotpot again?","Yes — just not weekly. Clear-broth instead of spicy, veggies over fatty slices, and no iced drinks with it. Frequency matters more than abstinence."],
["How fast does skin improve?","Skin follows lifestyle with a lag: give it 4 weeks of clean eating + earlier sleep before judging. The first signals are less oil and better morning breath."],
["Is this just 'acne' or something deeper?","Topical care still matters, but if breakouts cluster with oily skin, bitter taste and sticky stools, the pattern is systemic — treat the inside, not just the face."]
]}
,
{
"slug":"blood-stasis",
"title":"Blood Stasis in TCM: Easy Bruising, Dark Circles, Fixed Pain",
"desc":"Bruise from tiny bumps, dull complexion, dark circles, pain always in the same spot? That's Blood Stasis. Get things moving — safely.",
"kw":"blood stasis, easy bruising, dark circles, poor circulation, tcm body type",
"h1":"Blood Stasis: The Slow-Circulation Type",
"tagline":"Traffic jam in the bloodstream — everything moves, just too slowly.",
"lead":"Blood Stasis means blood isn't flowing as it should: it pools, thickens and stalls. The evidence shows up on your face (dull complexion, dark spots, heavy dark circles, dark lips) and in your body (bruises from tiny bumps, aches that always sit in the same fixed spot). Among the nine types, this is the one that most deserves professional attention alongside self-care.",
"check":["I bruise easily — a small bump leaves a dark mark","My complexion is dull, with dark spots or heavy dark circles","My lips look dark or purplish","I have unexplained aches in fixed spots","(For women) painful periods with dark clots","The veins under my tongue look swollen and dark purple"],
"why":["Sitting is the top driver: hours of stillness slow circulation, day after day.","Cold is the second: 'cold congeals blood' — chronic chill makes flow sluggish.","Emotional stagnation is the third: long-term Qi stagnation eventually drags blood into stasis — many Blood Stasis people are also Qi Stagnation types."],
"plan":{
"Eat":["Circulation-friendly foods: hawthorn, black fungus, onion, rose tea","Moderate amounts of good oils; avoid heavy, greasy meals that thicken the picture","Warm drinks over iced ones"],
"Move":["Non-negotiable: stand up every hour for 3–5 minutes","Daily brisk walking to raise the heart rate — the cheapest blood-moving therapy there is","Warm-ups matter; cold muscles flow worse"],
"Keep warm":["Protect neck, lower belly and ankles in cold weather","No ice drinks, no AC blasting on you all day","Foot soaks and warm compresses are simple and effective"],
"See a doctor":["Persistent pain in one fixed spot → medical checkup first, always","Significant, recurring or unexplained bruising → rule out blood disorders","Severe menstrual pain → get screened before self-treating"]},
"faq":[
["Is Blood Stasis dangerous?","Chronic poor circulation correlates with cardiovascular and gynecological issues over the long term. Self-care helps, but moderate-to-strong signs deserve a real medical workup — this type is not 'quiz and fix at home only'."],
["Are my period clots a sign?","Dark, clotty, painful periods fit the cold-stasis pattern. Warmth (heat packs, foot soaks, less cold food) often helps — but recurring severe pain needs screening."],
["What helps fastest?","Movement. Two weeks of daily brisk walking usually shows in complexion first. The dark spots and circles are slower — think months."]
]}
,
{
"slug":"qi-stagnation",
"title":"Qi Stagnation: When Stress Gets Stuck in Your Body",
"desc":"Frequent low moods, sighing, chest tightness, a lump in the throat with normal tests? That's Qi Stagnation. How to get things unstuck.",
"kw":"qi stagnation, stress, chest tightness, lump in throat, tcm body type",
"h1":"Qi Stagnation: The Stressed & Stuck Type",
"tagline":"The emotions go unexpressed — and the body keeps the receipts.",
"lead":"In TCM, Qi is supposed to flow. When emotions are chronically suppressed — stress, frustration, unspoken grievances — the flow stalls. The body then speaks for you: sighing, chest and rib-side tightness, a lump-in-the-throat feeling that swallows nothing (doctors find nothing wrong), and moods that dip with the weather.",
"check":["I often feel down, gloomy or low","I'm easily anxious, tense or sentimental","I sigh a lot or feel tightness in my chest","Something feels stuck in my throat; tests show nothing","My sleep is light and full of dreams","Rainy days and season changes noticeably affect my mood"],
"why":["The direct cause is suppression: feelings that never get expressed turn into 'stuck Qi'.","Indoor, sedentary, sun-deprived living amplifies it — moods fear darkness.","Left long enough, it compounds: stagnating Qi drags blood into stasis, or ignites into fire that burns Yin. Don't let it park."],
"plan":{
"Eat":["Moving teas: rose tea, chenpi (dried tangerine peel), bergamot tea","Regular meals — this type skips meals when stressed, which makes everything worse","Go easy on alcohol as a 'mood fix'; it lends relief and charges interest"],
"Move":["Daily outdoor time with sunlight — the single most effective habit here","Gentle, flowing exercise: Baduanjin, yoga, stretching, walking","Rhythm matters more than intensity; consistency unwinds the knots"],
"Express":["Talk to someone you trust — stagnation's fuel is silence","Journaling works: get the tangle out of your head onto paper","If low mood lasts weeks, sleep is broken, life is affected — see a professional. That's strength, not weakness"],
"Sleep":["Screens off an hour before bed — comparing lives at midnight feeds stagnation","Dim the lights after 10:30 pm; let the fire settle"]},
"faq":[
["Is the throat lump something serious?","When examinations find nothing, the classic TCM explanation is 'plum-pit Qi' — stagnant Qi in the throat. It typically worsens with stress and eases with relaxation. Still, get it checked once before settling on this explanation."],
["Do I need medication?","Mild patterns respond well to lifestyle: sunlight, movement, expression. Persistent low mood for weeks, severe insomnia, or affected daily functioning — seek professional help, medical or psychological. This quiz is not a substitute."],
["Does venting actually help?","Enormously. The whole pattern is 'stuck'. Saying it out loud — even without solutions — is the release mechanism. Better a friend than a bottle."]
]}
,
{
"slug":"allergic-type",
"title":"The 'Sensitive' TCM Body Type: Allergies Explained (Te Bing)",
"desc":"Allergic rhinitis, eczema, hives — reactions to everything? That's the Inherited (Te Bing) constitution. You can't 'cure' it, but you can absolutely control it.",
"kw":"allergic constitution, te bing, allergic rhinitis, eczema, hives, sensitive body type",
"h1":"Allergic (Te Bing): The Sensitive Type",
"tagline":"An immune system that's a little too vigilant.",
"lead":"This constitution means your immune system over-reacts to things that should be harmless: pollen, dust mites, foods, smells. In TCM it's called Te Bing — the 'special/inherited' type. The honest framing: it's rarely 'cured', but it's very controllable. Most people with this type can get it to the point where it barely affects daily life.",
"check":["I get allergic rhinitis: sneezing fits, runny nose, congestion","I get eczema or hives (raised itchy welts)","I react to medications, foods, pollen or smells","Symptoms spike when seasons change or environment changes","Someone in my family is also allergy-prone"],
"why":["Mostly inherited: your alarm threshold is simply set lower.","Environment is the amplifier: dust mites, pollen seasons, renovation smells, pet dander — more exposure, more flare-ups.","Low reserves make it worse: sleep-deprived, stressed, run-down bodies misreport more. Many people notice allergies flare when life is hardest."],
"plan":{
"Map":["Keep an allergy diary: when it flared, what you touched, ate, where you were","Three months of notes beats a decade of guessing","If possible, get allergy testing to turn guessing into knowing"],
"Avoid":["Once triggers are known, avoid them tactically: wash bedding hot and often in mite season, mask up in pollen season, ventilate after renovations","Change seasons defensively: start protection a week early, don't wait for the first sneeze","Strong smells (fresh paint, perfume, smoke) — minimize exposure"],
"Eat":["Mild, plain cooking as the baseline","Go slow on shellfish, alcohol and heavy spicy food during flare periods","Don't experiment with exotic 'remedies' — untested things are exactly what triggers this type"],
"Medicate":["Follow your prescription during flares; suffering 'to build tolerance' is not a strategy","With any history of severe reactions (facial swelling, breathing trouble), carry emergency medication and make sure family knows the plan","Over months, better sleep + regular exercise genuinely calms the overall reactivity"]},
"faq":[
["Can allergic constitution be cured?","Realistically: no guaranteed cure, but excellent control is normal — avoid triggers + steady routines + proper medication. Change the goal from 'cure' to 'control' and life gets much easier."],
["Can I keep a pet?","First find out whether you're allergic to dander. Some people coexist fine; others flare on contact. Test before adopting, not after."],
["Will my kids inherit this?","There's a family tendency, not a guarantee. Watch little kids for repeated eczema, nose-rubbing, or seasonal coughs — early avoidance is far easier than late management."]
]}
,
{
"slug":"balanced-type",
"title":"Balanced Constitution: The Healthiest TCM Body Type (How to Keep It)",
"desc":"Good energy, good sleep, quick adaptation — you're the Balanced type (Ping He). Congrats. Now here's how to not ruin it.",
"kw":"balanced constitution, ping he, healthy body type, tcm body type",
"h1":"Balanced (Ping He): The Envied Type",
"tagline":"You don't need fixing. You need defending.",
"lead":"Of the nine TCM body types, Balanced (Ping He) is the one everyone else is trying to get back to: solid energy, unbroken sleep, quick adaptation to weather and seasons. If the quiz says you're here — congrats, genuinely. But Balanced is not a lifetime title. It's a standing that must be defended, mostly against two enemies: complacency and random 'boosting'.",
"check":["I have plenty of energy and rarely feel tired","My voice is strong and clear","I sleep through the night","I adapt quickly to season and weather changes","My mood is steady","(The honest add-on) I've been surviving on this foundation while sleeping later than I should"],
"why":["Partly a gift of birth, partly the compound interest of decent habits.","The real risk is the slow slide: 'I feel fine' while grinding sleep debt, takeout and constant stress — one season later, the quiz says Yang Deficient or Yin Deficient.","The second risk is interference: balanced bodies don't need tonics, and random supplements (ginseng, ejiao, megadose vitamins) are how balanced people accidentally become Damp-Heat or Yin Deficient."],
"plan":{
"Eat":["Defend the three 'haves': regular timing, 70% full, mostly light cooking","Eat everything a little; nothing a lot","No routine supplements — a balanced system converts good food just fine"],
"Move":["Keep 2–3 workouts a week, sweating but not depleting","Don't let winter fully sideline you — a minimum viable routine beats zero"],
"Sleep":["Before 11 pm. This one habit is why you're Balanced; it's also how you stay there","Late nights are the fastest slide from Balanced to Yin Deficient — ask how we know"],
"Recheck":["Re-take the quiz every season change — drift shows up before symptoms do","Treat small signals seriously: newly light sleep, new dryness, new chilliness — retest early, correct cheaply"]},
"faq":[
["Should I take tonics or supplements since I'm 'healthy'?","No. Balanced is the target state; adding tonics pushes it off center — this is how balanced people develop heat or damp patterns. Spend the effort on sleep instead; the ROI is better."],
["Can I become another type later?","Easily. A month of late nights plus a summer of iced drinks is enough to slide toward Yin or Damp-Heat patterns. That's why seasonal re-testing matters — constitution is a snapshot, not an identity."],
["How do I know I'm still okay?","Two dials: the quiz score (Balanced range, low others) and the felt sense — sleep, energy, mood all steady. When either wobbles, correct early while it's cheap."]
]}
]

# ---------------- template ----------------
def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def article_html(a, all_slugs):
    faq_ld = {
      "@context":"https://schema.org",
      "@type":"FAQPage",
      "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in a["faq"]]
    }
    h = ['''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>''' + esc(a["title"]) + ''' | TCM Toolbox</title>
<meta name="description" content="''' + esc(a["desc"]) + '''">
<meta name="keywords" content="''' + esc(a["kw"]) + '''">
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">''' + json.dumps(faq_ld, ensure_ascii=False) + '''</script>
</head>
<body>
<div class="wrap">
<header class="top">
<a class="logo" href="index.html">TCM <em>Toolbox</em></a>
<a class="cta" href="''' + QUIZ_REL + '''">1-Min Quiz</a>
</header>
<h1>''' + esc(a["h1"]) + '''</h1>
<div class="meta">TCM Toolbox · <a href="''' + QUIZ_REL + '''">free body type quiz</a></div>
<p class="lead">''' + esc(a["tagline"]) + " " + esc(a["lead"]) + '''</p>''']

    CN = ["1.","2.","3.","4.","5."]
    sec = {"n":0}
    def nx():
        sec["n"] += 1
        return CN[sec["n"] - 1] + " "

    if "check" in a:
        h.append('<h2>' + nx() + 'Self-check: how many sound like you?</h2><div class="card"><ul class="ck">')
        h += ['<li>' + esc(x) + '</li>' for x in a["check"]]
        h.append('</ul><p style="font-size:13px;color:#6f665a;margin-top:10px">Three or more? You\'re probably this type — confirm with the quiz below.</p></div>')

    h.append('<h2>' + nx() + 'Why does this happen?</h2>')
    h += ['<p>' + esc(x) + '</p>' for x in a["why"]]

    h.append('<h2>' + nx() + 'What to do about it</h2>')
    for g, items in a["plan"].items():
        h.append('<div class="card"><h3 style="font-size:16px;color:#b03a2e;letter-spacing:1px;margin-bottom:8px">' + esc(g) + '</h3><ul class="ck">')
        h += ['<li>' + esc(x) + '</li>' for x in items]
        h.append('</ul></div>')

    h.append('<h2>' + nx() + 'FAQ</h2>')
    for q, ans in a["faq"]:
        h.append('<div class="faq"><h3>' + esc(q) + '</h3><p>' + esc(ans) + '</p></div>')

    h.append('''<div class="cta-box">
<p><b>Not sure of your type yet?</b><br>36 questions, 1 minute — find your TCM body type free.</p>
<a class="btn" href="''' + QUIZ_REL + '''">Take the Quiz</a>
</div>''')

    others = [x for x in all_slugs if x["slug"] != a["slug"]][:4]
    h.append('<div class="rel"><b>Read next:</b>')
    h += ['<a href="' + x["slug"] + '.html">' + esc(x["h1"]) + '</a>' for x in others]
    h.append('</div>')

    h.append('''<footer>
For wellness reference only — not medical advice. See a doctor if you feel unwell.<br>
© 2026 <a href="https://tizhi.cloudworkflowdone.com">TCM Toolbox</a>
</footer>
</div>
</body>
</html>''')
    return "\n".join(h)

def index_html(all_slugs):
    h = ['''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TCM Body Type Guides | TCM Toolbox</title>
<meta name="description" content="Plain-English guides to the nine TCM body types: Yang Deficiency, Yin Deficiency, Phlegm-Damp, Damp-Heat, Blood Stasis, Qi Stagnation, Allergic and Balanced — with practical tips.">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="wrap">
<header class="top">
<a class="logo" href="index.html">TCM <em>Toolbox</em></a>
<a class="cta" href="''' + QUIZ_REL + '''">1-Min Quiz</a>
</header>
<h1>TCM Body Type Guides</h1>
<p class="lead">One guide per body type: a self-check list, why it happens, and what to actually do — food, movement, sleep, no jargon.</p>''']
    for a in all_slugs:
        h.append('<div class="card"><h3 style="font-size:17px;margin-bottom:4px"><a href="' + a["slug"] + '.html" style="color:#2f2a24;text-decoration:none">' + esc(a["title"]) + '</a></h3><p style="font-size:14px;color:#6f665a">' + esc(a["tagline"]) + '</p></div>')
    h.append('''<div class="cta-box">
<p><b>Quiz first, then read the right guide</b><br>36 questions to find your dominant type.</p>
<a class="btn" href="''' + QUIZ_REL + '''">Take the Quiz</a>
</div>
<footer>For wellness reference only — not medical advice.<br>© 2026 <a href="https://tizhi.cloudworkflowdone.com">TCM Toolbox</a></footer>
</div>
</body>
</html>''')
    return "\n".join(h)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    frag_rows = []
    for a in ARTICLES:
        path = os.path.join(here, a["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(article_html(a, ARTICLES))
        frag_rows.append('<url><loc>' + EN_SITE + a["slug"] + '.html</loc><priority>0.8</priority></url>')
        print("OK", path)
    with open(os.path.join(here, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html(ARTICLES))
    print("OK index.html")
    with open(os.path.join(here, "sitemap-fragment.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(frag_rows))
    print("OK sitemap-fragment.xml")
