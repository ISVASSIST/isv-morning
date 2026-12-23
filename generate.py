#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Thursday, 24 December 2026',
'{{WEATHER_1}}': 'THU 24 DEC · 🌦️ Christmas Eve: a shower or two, 17 to 19°C',
'{{WEATHER_2}}': 'FRI 25 DEC · ⛅ Christmas Day: partly cloudy, 21 to 23°C',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'SAT 26 DEC · 🌦️ Boxing Day: chance of showers, 21 to 23°C',
'{{WEATHER_3_CLASS}}': 'rain',
'{{WEATHER_4}}': 'SUN 27 DEC · 🌦️ Shower or two clearing, 22 to 25°C',
'{{WEATHER_5}}': 'MON 28 DEC · 🌤️ Cloud clearing, 25 to 26°C',
'{{WEATHER_ALERT}}': "A cold one after Tuesday's heat. Expect a shower or two, most likely this morning and early afternoon, with a fresh southerly making it feel cooler. Christmas Day looks like the best of the next three days, with only a small chance of rain. If you have any coating work to finish today, check the dew point and steel temperature first, because cool, damp steel is slow to cure and quick to flash rust. (These figures come from published forecasts for Frankston and Melbourne, not a live Carrum Downs reading, so check the BoM before you set up the outdoor table.)",
'{{WORLD_1_FLAG}}': '🇺🇦 🇷🇺 UKRAINE · RUSSIA',
'{{WORLD_1_HEADLINE}}': 'Russian Barrage Kills at Least 17 in Ukraine Hours Before a Christmas Ceasefire',
'{{WORLD_1_SUMMARY}}': 'Russia hit Kyiv, Zaporizhzhia and other Ukrainian cities with an hours-long missile and drone attack yesterday. The Associated Press put the toll at 17 dead with dozens wounded, though counts vary between outlets. President Zelenskyy said Russia used 36 ballistic missiles, 40 cruise and air-launched missiles and more than 240 attack drones. A 48-hour truce, agreed after separate calls between Donald Trump and the two leaders, was due to start at 11:01pm Kyiv time, which is about 8am today in Melbourne. Two more pauses are planned, for New Year and for Orthodox Christmas in early January. Earlier truces have been broken, so the next two days are the real test.',
'{{WORLD_1_URL}}': 'https://www.aljazeera.com/news/2026/12/23/russia-pounds-ukraines-kyiv-zaporizhzhia-ahead-of-christmas-ceasefire',
'{{WORLD_2_FLAG}}': '🇺🇸 🇮🇱 USA · ISRAEL · IRAN',
'{{WORLD_2_HEADLINE}}': "Trump Says He Has 'No Immediate Plan' to Strike Iran After Meeting Israel's New Leader",
'{{WORLD_2_SUMMARY}}': 'Donald Trump met Israeli Prime Minister Gadi Eisenkot at Mar-a-Lago on Tuesday, their first face-to-face talks. Trump said there was no immediate plan for new military action against Iran. Eisenkot said Israel would do everything in its power to stop Iran getting nuclear weapons, and agreed in principle to a new dialogue with Syria. There was no announced breakthrough on Gaza and no timetable for withdrawing Israeli troops. The comments mattered at the bowser too: oil prices fell yesterday as traders worried a little less about supply.',
'{{WORLD_2_URL}}': 'https://www.aljazeera.com/news/2026/12/23/trump-meets-israels-eisenkot-says-he-has-no-immediate-plan-on-iran',
'{{ECON_1_FLAG}}': '🛍️ RETAIL',
'{{ECON_1_HEADLINE}}': 'Boxing Day Sales Tipped to Hit a Record $1.64 Billion, but Inflation Is Rising Faster',
'{{ECON_1_SUMMARY}}': "Australians are forecast to spend a record $1.64 billion on Boxing Day, according to Australian Retail Council and Roy Morgan figures. That's up 3.6% on last year, but inflation is running at 4.9%, so shoppers are likely to take home less for their money. Spending from Christmas Day to New Year's Eve is tipped to pass $4 billion, up 4.2%. Many shops have started their sales early after a quiet spell since Black Friday, and David Jones has begun closing stores after collapsing into administration. If tools or workshop gear are on your list, early discounts may be worth a look, but only for things you were going to buy anyway.",
'{{ECON_1_URL}}': 'https://www.abc.net.au/news/2026-12-24/retail-sector-struggling-with-tough-economy-before-boxing-day/107527444',
'{{ECON_2_FLAG}}': '⛽ FUEL',
'{{ECON_2_HEADLINE}}': 'Oil Jumps to Nearly US$94, Then Eases: Melbourne Pump Prices Are Steady for the Holiday Drive',
'{{ECON_2_SUMMARY}}': "Brent crude settled at US$93.90 a barrel on Tuesday, up 3.6%, after the Houthis claimed new strikes on Saudi energy sites and tankers were reported on fire near the Strait of Hormuz. It fell back to around US$91 in trading yesterday after Trump's comments on Iran. Melbourne wholesale diesel was about 219.6 cents a litre yesterday, and one price tracker had diesel averaging about 242 cents at the pump. Unleaded is averaging roughly 193 to 196 cents, with the cheapest servos, around Noble Park and Keysborough, near 180. Oil is still well above its mid-December low of US$82.61, so prices could creep up over the next week or two. If you're driving a long way, filling up at a cheap servo before you go makes sense.",
'{{TECH_1_FLAG}}': '🛡️ AI SAFETY',
'{{TECH_1_HEADLINE}}': "Google Adds an AI 'Supervisor' That Checks What Other AI Agents Do Before They Do It",
'{{TECH_1_SUMMARY}}': "Google DeepMind has built a security agent that reviews the actions of AI agents, such as running a command or opening a web link, before they happen. It targets a trick where hidden instructions in a web page or email hijack your AI assistant. In testing, successful attacks fell from about 1% with existing protections to about 0.45%, while Google says nearly 99% of actions in its own internal work went through uninterrupted. It's rolling out gradually, including in parts of the Gemini app. It's a real improvement, but not zero risk. If you let an AI tool read your inbox, keep a person in charge of anything that sends money or changes bank details.",
'{{TECH_1_URL}}': 'https://www.helpnetsecurity.com/2026/12/23/google-deepmind-oversight-agent/',
'{{TECH_2_FLAG}}': '⚖️ AI RULES',
'{{TECH_2_HEADLINE}}': 'Big AI Companies Put Forward Their Own Rules Before the New US Congress Can',
'{{TECH_2_SUMMARY}}': "Microsoft, OpenAI, Anthropic, Google and Meta are all pitching ideas for US AI laws before Democrats take control of Congress in January, Reuters reported on Tuesday. Microsoft wants compulsory safety testing of the most advanced models before release. OpenAI wants a new federal agency, and Anthropic wants independent auditors inside AI labs. President Trump has rejected new AI rules, and none of the bills proposed so far has become law. (This briefing is put together with Anthropic's Claude, so weigh that accordingly.) Nothing changes for your business today, but US rules tend to shape the tools we end up using here.",
'{{ROBOT_1_FLAG}}': '🏗️ HEAVY INDUSTRY',
'{{ROBOT_1_HEADLINE}}': 'South Korean Firm Unveils a 2-Tonne, 2.9-Metre Humanoid Built for Shipyards and Steelworks',
'{{ROBOT_1_SUMMARY}}': "KNR Systems revealed a full-body prototype of its Super Humanoid yesterday. It stands about 2.9 metres tall, weighs around 2 tonnes, and is rated to lift 300 kg with each arm, or 600 kg with both. The target jobs are shipbuilding, steel, construction, disaster response and pulling down nuclear plants. It isn't a robot worker yet, though: it's operated remotely, with a version carrying a pilot in a cabin and then full autonomy planned later. One report says the lifting demonstration stopped at 180 kg, well short of the headline figure. Even so, a remote-controlled machine that keeps people out of dangerous spots is an easier sell in heavy industry than one that folds laundry.",
'{{ROBOT_1_URL}}': 'https://interestingengineering.com/ai-robotics/knr-systems-super-humanoid-industrial-robot',
'{{AUS_1_HEADLINE}}': 'Coles Picks Up About $360 Million in Extra Sales as Woolworths Struggles After Cyber Attack',
'{{AUS_1_SUMMARY}}': "Coles told the share market yesterday that it gained roughly $360 million in extra sales between 8 and 22 December, while Woolworths was dealing with a cyber attack that shut its online ordering and disrupted deliveries to stores. Woolworths says stock is improving, but some shelves are still patchy and online shopping will stay off until the new year. UBS expects about half of Woolworths' lost sales to go to Coles, with Aldi and independent grocers also gaining. If you still need something for tomorrow's lunch, go early and have a second shop in mind.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-23/coles-sales-boost-as-woolworths-struggles-to-recover/107527820',
'{{AUS_2_HEADLINE}}': 'Gina Rinehart Gives $8 Million to Campaign Group Advance Days Before Donation Caps Start',
'{{AUS_2_SUMMARY}}': 'Mining billionaire Gina Rinehart confirmed yesterday that she has donated $8 million to the federal election fund of conservative campaign group Advance, which wants to defeat the Albanese government. She had offered $2 for every $1 the group raised by midday Tuesday. From 1 January, new laws will cap annual political donations at $50,000 per recipient and limit campaign spending. Advance says it has raised $12.8 million in little more than a week.',
'{{VIC_1_HEADLINE}}': 'At Least Three Homes Lost at Dereel, and Some Families Will Be Displaced for Christmas',
'{{VIC_1_SUMMARY}}': "The CFA has confirmed at least three homes and three other structures were destroyed by Tuesday's fires around Dereel, south of Ballarat. One report puts the burnt area at about 1,750 hectares. People from Enfield, Rokewood and Corindhap were cleared to go home, but a 'not safe to return' warning was still in place for Dereel yesterday evening. The incident controller said most residents should be able to return today, though some will still be displaced over Christmas. Police are investigating the cause and want to hear about any suspicious activity beforehand. Check VicEmergency for the latest before travelling that way.",
'{{SCI_1_FLAG}}': '🦴 FOSSILS',
'{{SCI_1_HEADLINE}}': 'Famous Spanish Fossil Site Turns Out to Be 1.3 Million Years Older Than Thought',
'{{SCI_1_SUMMARY}}': "Camp dels Ninots, an old volcanic crater in north-east Spain known for its fossils, has been re-dated to about 4.42 million years ago. Earlier estimates were closer to 3.1 to 3.3 million. Researchers matched the magnetic direction locked into the layers of mud with the known history of Earth's magnetic field flipping, and dated the eruption that formed the crater to about 4.7 million years ago. The new date puts the site at the start of a naturally warm period, so it shows how Europe's plants and animals responded as the climate heated up. The study is in Scientific Reports and was covered by Phys.org yesterday.",
'{{INSIGHT_TITLE}}': "Write January's First Morning Today: Let AI Turn Your Loose Ends Into a Restart List",
'{{INSIGHT_BODY}}': "The first day back is often lost to working out where everything was up to. Fix that before you lock up. Walk the workshop and record a two-minute voice note on your phone: jobs half done, quotes waiting on an answer, parts on order, gear that needs fixing, and who promised what. Leave out passwords and private customer details. Then give the transcript to an AI tool and ask: 'Turn this into a one-page restart list for our first morning back. Put it in order of urgency, give each item an owner, and list anything I've left unclear as a question.' Answer the questions while it's all still fresh, because you won't remember in two weeks. Print one copy for the bench and save another on your phone. It takes about 15 minutes, and it means you can stop carrying the list around in your head over Christmas lunch.",
'{{FACT_1}}': "Tonight's full moon is the closest since 2018, at roughly 356,700 km from Earth. It rises over Melbourne at about 9:16pm, around half an hour after sunset. Look low in the east, if the cloud allows.",
'{{FACT_2}}': "On Christmas Eve 1968, Apollo 8 became the first crewed spacecraft to orbit the Moon. That day astronaut Bill Anders took 'Earthrise', the famous photo of Earth coming up over the lunar horizon, and the crew's live broadcast reached hundreds of millions of people.",
'{{FACT_3}}': 'The Christmas cracker is usually credited to London confectioner Tom Smith in 1847. He began with sweets in a twist of paper, copied from French bonbons, and the bang is said to have been inspired by the crackle of a log fire.',
'{{JOKE_SETUP}}': 'Why is Santa the only contractor who has never had a dispute over a job?',
'{{JOKE_PUNCHLINE}}': "He gets the scope in writing, checks it twice, and he's gone before anyone can ask for a variation.",
'{{CLOSING_QUOTE}}': '"I will honour Christmas in my heart, and try to keep it all the year."',
'{{CLOSING_ATTR}}': '— Charles Dickens, A Christmas Carol',
'{{CLOSING_MESSAGE}}': "Merry Christmas Eve, Liall. It's a cool, showery Thursday, so finish what has to be finished, write the restart list, and lock the gate with a clear head. Spare a thought for the Dereel families and the CFA volunteers who spent this week helping them. If the cloud breaks tonight, step outside a little after 9:15 and look east for the moon. Have a safe and happy Christmas.",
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
