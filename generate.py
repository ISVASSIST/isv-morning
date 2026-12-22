#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Wednesday, 23 December 2026',
'{{WEATHER_1}}': 'WED 23 DEC · 🌧️ Cool change, rain and a possible storm, low to mid 20s',
'{{WEATHER_2}}': 'THU 24 DEC · 🌦️ Christmas Eve: a shower or two, about 17 to 22°C',
'{{WEATHER_2_CLASS}}': 'rain',
'{{WEATHER_3}}': 'FRI 25 DEC · ⛅ Christmas Day: partly cloudy, about 21 to 23°C',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'SAT 26 DEC · ☁️ Boxing Day: mostly cloudy, about 21°C, chance of rain',
'{{WEATHER_5}}': 'SUN 27 DEC · 🌧️ Rain possible, about 22°C (early outlook)',
'{{WEATHER_ALERT}}': 'The heatwave should be over. The cool change was forecast to reach Melbourne after midnight, with rain, gusty winds and possible thunderstorms. Forecasts differ on the detail: some have today reaching only about 22°C, while one for Frankston has 28°C, and that one suggests 30 mm or more of rain. For blasting and coating work, treat today as an indoor day. Bare steel will flash rust quickly in this humidity, so check the dew point and steel temperature before any coating goes on. Tomorrow looks showery too, and Friday looks like the driest day of the five. (These figures come from published forecasts for Frankston and Melbourne, not a live Carrum Downs reading, so check the BoM before you lock anything in.)',
'{{WORLD_1_FLAG}}': '🇮🇷 🇮🇶 IRAN · IRAQ',
'{{WORLD_1_HEADLINE}}': 'Iran Blames the US for a Drone Strike in Iraq That Killed Three Iranians and an Iraqi',
'{{WORLD_1_SUMMARY}}': "A drone hit a vehicle on Monday on the highway between Basra and Baghdad, in Iraq's southern Dhi Qar province. Iran's foreign ministry blamed 'American criminals' and its security chief threatened 'painful revenge'. Iraqi officials told the Associated Press that the dead were a commander of the Iran-backed Kataib Hezbollah militia and three advisers linked to Iran's Revolutionary Guard, while Iranian news agencies described some of them as staff of private companies. US news site Axios reported that American officials said the US carried out the strike. Iraq's government called it a violation of its sovereignty but didn't name who was responsible. It's the first strike of its kind in Iraq in months, and any escalation could feed into oil prices.",
'{{WORLD_1_URL}}': 'https://www.aljazeera.com/news/2026/12/22/mystery-drone-attack-kills-one-iraqi-and-three-iranians-what-do-we-know',
'{{WORLD_2_FLAG}}': '🇺🇸 🇨🇳 USA · CHINA',
'{{WORLD_2_HEADLINE}}': 'China Threatens Countermeasures After US Congress Passes AI Chip Export Bill 331–0',
'{{WORLD_2_SUMMARY}}': "The US House of Representatives voted 331–0 on Monday for a package of export controls on advanced AI chips, a day after the Senate passed it unanimously. It isn't a blanket ban, but it is designed to keep top-end chips such as Nvidia's Blackwell out of China. It also gives Congress oversight of export licences and includes location-tracking technology to stop chips being smuggled. China's Commerce Ministry said it will 'resolutely take countermeasures' if the US goes ahead, without saying what they would be. The bill now goes to President Trump, and the White House hasn't said whether he will sign it.",
'{{WORLD_2_URL}}': 'https://qz.com/china-countermeasures-ai-chip-export-bill-congress-122226',
'{{ECON_1_FLAG}}': '🏦 INTEREST RATES',
'{{ECON_1_HEADLINE}}': 'RBA Minutes Say Rates Could Still Go Up in 2027, Cooling Hopes of Early Cuts',
'{{ECON_1_SUMMARY}}': "Minutes from the Reserve Bank's December meeting, released yesterday, show the board can see plausible scenarios for rate rises in 2027 as well as for cuts. The cash rate was held at 4.85% in a unanimous vote. Members think higher rates are working to slow the economy, but RBA staff expect inflation to stay above 3% until late 2027, and the board wants clear proof it is heading back to target before easing. The ASX 200 closed up just 0.17% at 8,890.6, and the Australian dollar was around 64.8 US cents. If you have an equipment loan, overdraft or variable mortgage, budget on today's repayments continuing well into next year, and treat any cut as a bonus.",
'{{ECON_1_URL}}': 'https://www.abc.net.au/news/2026-12-22/asx-markets-business-live-news-dec22-2026/107523828',
'{{ECON_2_FLAG}}': '⛽ FUEL',
'{{ECON_2_HEADLINE}}': 'Oil Pauses Near US$90 and Wholesale Diesel Is Steady, but Melbourne Petrol Has Crept Up',
'{{ECON_2_SUMMARY}}': "Brent crude was trading between about US$90 and US$91 a barrel yesterday, flat to slightly lower after a four-day rise. Attacks on shipping near the Strait of Hormuz are pushing prices up, while higher Saudi exports are holding them down. Australian Institute of Petroleum wholesale figures put diesel at about 219 cents a litre, a little below the 221 cents of a week ago. At the pump, one price tracker had Melbourne unleaded averaging about 194 cents yesterday, up 2.3 cents in a week. There's no sign of a sudden diesel jump before Christmas, so there's no need to panic-fill, but it's still worth comparing servos before a long holiday drive.",
'{{TECH_1_FLAG}}': '🔎 AI SEARCH',
'{{TECH_1_HEADLINE}}': "Google Deletes Its Own Blog Post Saying AI Answers Send 'Far Fewer People' to Websites",
'{{TECH_1_SUMMARY}}': "Google has pulled a Google Cloud blog post, published on 15 December, that said far fewer people click through to the source when AI answers their question. Google called it an 'editorial lapse' and said the post was framed too broadly and didn't reflect Google Search's guidance. Google Search has previously said that clicks to websites were holding steady. The post also warned that if AI crawlers can't read your page, your business won't make it into the answer. That part is useful for any small business: put your services, suburbs and phone number on your website as plain text, not just inside images or PDFs.",
'{{TECH_1_URL}}': 'https://thenextweb.com/news/google-deleted-post-ai-search-far-fewer-clicks-editorial-lapse',
'{{TECH_2_FLAG}}': '🧠 AI MODELS',
'{{TECH_2_HEADLINE}}': 'Anthropic Releases Claude Opus 5.6 and Sonnet 5.6, and Free Users Get the New Sonnet',
'{{TECH_2_SUMMARY}}': "Anthropic released two updated AI models on Monday, with improvements in operating a computer and in spatial reasoning. Sonnet 5.6 is now the default on Claude's free plan, while Opus 5.6 is included in the paid plans, which start at US$20 a month. The per-use prices for software developers haven't changed. Early coverage is mostly positive but not entirely: one report says Opus 5.6 scored lower than the previous version on a test of office-style tasks. (This briefing is put together with Claude, so weigh this one accordingly.) If you already use an AI tool for quotes or emails, rerun one job you know well after any update and compare the results before you rely on it.",
'{{ROBOT_1_FLAG}}': '🏭 FACTORY ROBOTS',
'{{ROBOT_1_HEADLINE}}': "Beijing's X-Humanoid Picks Wheels Over Legs for Its New Factory Robot",
'{{ROBOT_1_SUMMARY}}': "Chinese developer X-Humanoid has put wheels instead of legs on TianYi 3.0, its latest human-shaped robot for industrial work, Digitimes reported yesterday. It was launched in Beijing on Saturday. The company says each arm can handle up to 11 kg, it can reach about 2 metres, and it runs for around 1,000 hours between failures. That is about six months of single-shift work, but ordinary industrial robot arms are typically rated for tens of thousands of hours. No price or delivery date has been published and the claims haven't been independently tested. The choice makes sense, though: factory floors are flat, and wheels are simpler and steadier than legs. The open question is whether it can pay for itself quickly enough for customers to buy.",
'{{ROBOT_1_URL}}': 'https://digitimes.com/news/a20261222VL211/robot-industrial-cost-2027.html',
'{{AUS_1_HEADLINE}}': 'Leaders Urge Australians Not to Panic Buy as Spy Agency Blames Criminals for the Cyber Attacks',
'{{AUS_1_SUMMARY}}': "After yesterday's national cabinet meeting, Prime Minister Anthony Albanese asked people to shop as usual and buy only what they need, saying there's no reason to stockpile. Australian Signals Directorate chief Abigail Bradshaw said she is confident the attackers are 'opportunistic criminals' based offshore, not foreign governments. The agency has logged 1,089 cyber incident reports since 1 July, up 70% from 639 in the same period last year. Leaders backed four steps for everyone: passkeys or long passphrases, multi-factor authentication, software updates and file backups. Cybersecurity Minister Tony Burke has warned another wave may come.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-22/criminals-cyber-attacks-stockpile-supermarkets-albanese/107528032',
'{{AUS_2_HEADLINE}}': 'South Australia Cuts Power to More Than 10,000 Properties to Stop Lines Starting Bushfires',
'{{AUS_2_SUMMARY}}': 'SA Power Networks switched off electricity to more than 10,000 homes and businesses on the Yorke and Eyre peninsulas yesterday as a precaution, with fire danger there rated catastrophic and temperatures around 40°C. About 4,000 properties were still without power at 8pm. In the Riverland, a bushfire at Pata, south of Loxton, was downgraded to a Watch and Act warning last night but was not yet under control. Anyone driving to Adelaide or the Riverland for Christmas should check for road closures before leaving.',
'{{VIC_1_HEADLINE}}': "Towns South of Ballarat Told to Leave as Fires Burn on Victoria's Hottest Day of the Summer",
'{{VIC_1_SUMMARY}}': "People in Dereel, Enfield, Rokewood, Rokewood Junction and Corindhap were told to leave immediately yesterday as two fast-moving grassfires burned about 30 km south of Ballarat. The State Control Centre said property losses were likely, but it wasn't yet clear whether homes or sheds were hit. Another grassfire burned at Mount Cottrell on Melbourne's western edge. Melbourne fell short of the 41°C forecast: Point Cook reached 39.9°C and Olympic Park 38.8°C. The change was expected to bring rain, but also erratic winds that could make firefighting harder at first. This is the picture as of last night, so check VicEmergency for the latest warnings before heading west.",
'{{SCI_1_FLAG}}': '⚛️ PHYSICS',
'{{SCI_1_HEADLINE}}': 'Rare Potassium Atoms Help Explain Why Radioactive Decay Runs Slower Than the Theory Says',
'{{SCI_1_SUMMARY}}': "For decades, a common type of radioactivity called beta decay has run slower in many atoms than simple calculations predict. A team working at the FRIB particle accelerator in Michigan measured potassium-54, an unstable form of potassium packed with extra neutrons, as it turned into calcium-54. The results matched theory very closely once the calculations allowed for pairs of particles in the nucleus acting together, rather than each one acting alone. That matters because beta decay controls how heavy elements such as gold are built in violent cosmic events. The paper is in this month's Nature Communications and was featured by Phys.org this week.",
'{{INSIGHT_TITLE}}': 'Backups Only Count If They Work: Have AI Write a 20-Minute Restore Test Before You Lock Up for Christmas',
'{{INSIGHT_BODY}}': "File backups were one of the four steps national cabinet backed yesterday, and they're the one small businesses most often assume is already sorted. Many find out it isn't on the day they need it. Ask an AI tool: 'I run a small trade business. My quotes, invoices, job photos and accounts are kept in these places. Write me a simple test to prove I can get each one back.' List only the places, such as the office PC, phone, Xero or OneDrive, and never paste in passwords. Then do the test: pick one old quote, one job photo and one invoice, and restore each from the backup, not the original. If one won't come back, you've found the hole while it's still cheap to fix. Finally, copy the important files to an external drive, unplug it and take it home. Ransomware can't lock a drive that isn't connected. Put a repeat test in the calendar for the end of March.",
'{{FACT_1}}': "Today, 23 December, is Festivus, the 'holiday for the rest of us' made famous by a 1997 episode of Seinfeld. It was a real family tradition of writer Dan O'Keefe, whose father invented it in the 1960s. The well-known aluminium pole was added for the show: the real family put a clock in a bag and nailed it to the wall.",
'{{FACT_2}}': "Tomato flowers hold their pollen so tightly that it has to be shaken out. Bumblebees do it by gripping the flower and vibrating their flight muscles, which is called buzz pollination. Honeybees can't do it, but Australia's native blue-banded bees can.",
'{{FACT_3}}': "Nvidia's Blackwell AI chips, the ones at the centre of the US export bill, are named after David Blackwell, an American mathematician known for his work in game theory and statistics. He was the first Black scholar inducted into the US National Academy of Sciences.",
'{{JOKE_SETUP}}': "Why is Festivus the flagpole installer's favourite holiday?",
'{{JOKE_PUNCHLINE}}': 'The only decoration is a bare aluminium pole, so he quotes it as a full Christmas display.',
'{{CLOSING_QUOTE}}': '"If you can\'t stand the heat, get out of the kitchen."',
'{{CLOSING_ATTR}}': '— popularised by Harry S. Truman',
'{{CLOSING_MESSAGE}}': 'Happy Wednesday, and well done getting through the hottest day of the summer so far. The cool change makes today a good one for the indoor jobs: quotes, invoices, a tidy workshop and that backup test. Keep bare steel under cover and dry, and spare a thought for the crews and families around Dereel this morning. Two sleeps to Christmas. Finish what matters, leave the rest for the new year, and enjoy the cooler air.',
}

with open("template.html", "r", encoding="utf-8") as f:
    html = f.read()

for placeholder, value in replacements.items():
    html = html.replace(placeholder, value)

remaining = re.findall(r"\{\{[A-Z_0-9]+\}\}", html)
if remaining:
    print(f"WARNING: Unreplaced placeholders: {remaining}")
else:
    print("All placeholders replaced successfully.")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("index.html written successfully.")
