#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Wednesday, 30 December 2026',
'{{WEATHER_1}}': 'WED 30 DEC · 🌦️ Much cooler, 14 to 21°C, 60% chance of a shower',
'{{WEATHER_2}}': "THU 31 DEC · 🌦️ New Year's Eve, 12 to 20°C, possible shower",
'{{WEATHER_2_CLASS}}': 'rain',
'{{WEATHER_3}}': "FRI 1 JAN · ☁️ New Year's Day, 12 to 21°C, cloudy, slight chance of a shower",
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'SAT 2 JAN · 🌤️ Mostly sunny, 11 to 24°C',
'{{WEATHER_5}}': 'SUN 3 JAN · 🌤️ Mostly sunny, about 24°C',
'{{WEATHER_ALERT}}': "The heat has gone. The Bureau forecasts only 0 to 1mm of rain today, with west to south-westerly winds of 20 to 30km/h. The UV index is still forecast to reach 12, which is extreme, so don't skip the sunscreen because it feels cool. Yesterday's Total Fire Ban ran until 11:59pm. We couldn't confirm today's fire restrictions, so check the CFA website before any outdoor hot work. (These figures come from Bureau, WillyWeather and AccuWeather forecasts found through search. We couldn't open the live pages, so check them before you lock in plans.)",
'{{WORLD_1_FLAG}}': '🇺🇳 UN · CUBA · USA',
'{{WORLD_1_HEADLINE}}': 'UN Chief, China and Russia Condemn US Strikes on Cuba at Emergency Meeting',
'{{WORLD_1_SUMMARY}}': 'The UN Security Council met on Tuesday, a day after US jets hit a military site and shipyard in Havana. Secretary-General António Guterres said the force of law must prevail over the law of force. The US ambassador said President Trump acted to protect the American homeland. The council can do little, because the US can veto any resolution against it. Prime Minister Anthony Albanese has urged both countries to return to dialogue and diplomacy.',
'{{WORLD_1_URL}}': 'https://www.npr.org/2026/12/29/nx-s1-6095061/un-security-council-emergency-meeting-trump-cuba-attack',
'{{WORLD_2_FLAG}}': '🇺🇦 UKRAINE · RUSSIA',
'{{WORLD_2_HEADLINE}}': 'Russia and Ukraine Set to Swap 700 Prisoners Each as Kyiv Braces for Missiles',
'{{WORLD_2_SUMMARY}}': "A Russian lawmaker says each side will release 700 prisoners of war today and tomorrow, and a Ukrainian official has confirmed a swap is set for this week. The fighting hasn't eased. Euronews reports a Russian attack killed three people in the north-eastern Sumy region, and President Zelenskyy says Russia is preparing another massive strike this week.",
'{{WORLD_2_URL}}': 'https://pbs.org/newshour/world/russia-and-ukraine-set-to-swap-700-more-pows-this-week',
'{{ECON_1_FLAG}}': '⛽ OIL · FUEL',
'{{ECON_1_HEADLINE}}': 'Oil Hovers Around US$90 After Two Tankers Are Hit Near the Strait of Hormuz',
'{{ECON_1_SUMMARY}}': "Brent crude was about US$89.92 a barrel late last night our time, after climbing above US$91 earlier in the day. Two tankers were struck near Oman on Monday, and Iran has turned down a US offer of direct talks. In Melbourne, FuelRadar had regular unleaded averaging 201.5 cents a litre yesterday, up 7.4 cents in a week. The cheapest was still 179.9 in Keysborough. Its latest Melbourne diesel average, from Monday, was 244.8. With unleaded creeping up, it's worth comparing prices before you fill the ute.",
'{{ECON_1_URL}}': 'https://www.cnbc.com/2026/12/29/oil-price-today-wti-brent-hormuz.html',
'{{ECON_2_FLAG}}': '🧰 APPRENTICES · CHANGES FRIDAY',
'{{ECON_2_HEADLINE}}': 'Tomorrow Is the Last Day to Start an Apprentice on the Current Incentive Rates',
'{{ECON_2_SUMMARY}}': "This was announced in the May federal budget, but it takes effect on Friday. The top employer payment under the Key Apprenticeship Program, which covers housing construction and clean energy trades, drops from $5,000 to $4,000. The Priority Hiring Incentive for other in-demand trades stays at up to $2,500. Most employers with 200 or more staff lose access to both, so small businesses are still in. Apprentices who start before 1 January keep the current rates. We're relying on industry summaries here, so check your trade with an apprenticeship support provider before you count on the money.",
'{{TECH_1_FLAG}}': '🕵️ AI · PRIVACY',
'{{TECH_1_HEADLINE}}': 'Anthropic Pulls a Hidden Device Check From Its Claude Desktop App and Apologises',
'{{TECH_1_SUMMARY}}': "A software developer found an encrypted module in the Claude desktop app that was collecting details about users' computers. Anthropic says it was a fraud-prevention test on fewer than 10% of Free, Pro, Max and Ultra accounts using the app, and that it didn't read chats, documents or typing. It admits the code went further than it needed to and says it is deleting the data. If you use the app on Windows or Mac, update it: the module was removed in version 20.3155.2. (For transparency, this briefing is put together by Claude, which Anthropic makes.)",
'{{TECH_1_URL}}': 'https://www.engadget.com/2358950/anthropic-removes-device-fingerprinting-code-from-claude-apps/',
'{{TECH_2_FLAG}}': '🩺 AI · SECURITY',
'{{TECH_2_HEADLINE}}': "Researchers Talk Amazon's Health Chatbot Into Describing Its Own Inner Workings",
'{{TECH_2_SUMMARY}}': "Security firm Rein says it used plain-English messages and made-up conversation history to convince Amazon's Health AI it was dealing with someone in charge. The bot then listed 58 internal tools. Amazon says the claims are overstated, but accepts the bot shouldn't have shared the information. It says fixes are in place, and there's no public evidence that real patient data was taken. If you ever put a chatbot on your website, assume a customer can talk it into sharing anything it can see, and don't connect it to private records.",
'{{ROBOT_1_FLAG}}': '🇯🇵 HUMANOIDS · CONSTRUCTION',
'{{ROBOT_1_HEADLINE}}': 'Japanese Humanoid on Trial at Building Sites Will Show Off Brain-Wave Control',
'{{ROBOT_1_SUMMARY}}': "Tokyo's Donut Robotics says its cinnamon 2 humanoid is being trialled for inspection and security work at major construction sites in Japan. It leases for 250,000 yen a month, or roughly US$1,600. At the CES tech show in Las Vegas next week, a user wearing an Emotiv headset will steer it and have it pick up objects using brain signals. The brain control is only a demo and isn't part of the site work. The companies haven't said how many robots are on trial or who the customers are.",
'{{ROBOT_1_URL}}': 'https://siliconangle.com/2026/12/28/donut-robotics-to-show-off-a-humanoid-robot-users-control-with-their-brain-waves/',
'{{AUS_1_HEADLINE}}': "Hawthorn's Jarman Impey Dies After Boat Capsizes on the Murray",
'{{AUS_1_SUMMARY}}': "The 31-year-old AFL player died after a boat carrying four men overturned near Torrumbarry, west of Echuca-Moama, on Monday evening. The other three were brought to shore and treated by paramedics. Impey's body was found yesterday after the search resumed. Police say no other vessel was involved. He is survived by his partner and son, and Hawthorn has described him as a special person.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-29/jarman-impey-named-afl-player-missing-murray-river/107542428',
'{{AUS_2_HEADLINE}}': 'South Australia Comes Through Its Catastrophic Fire Day Largely Unscathed',
'{{AUS_2_SUMMARY}}': "Two significant grass fires, at Swan Reach and Wirrina Cove, caused no loss of life or homes. The Swan Reach fire burned more than 1,100 hectares. SA Power Networks had warned about 75,000 customers that it might cut power to stop lines sparking fires, but didn't need to. About 11,000 people still lost power because of equipment damage.",
'{{VIC_1_HEADLINE}}': 'Victoria Avoids the Worst: More Than 50 Fires, All Contained',
'{{VIC_1_SUMMARY}}': "Four fires in the west reached emergency-warning level yesterday, but all were later downgraded. The CFA's chief officer said more than 50 fires across the state had been contained, and we found no reports of homes lost. Some areas had gusts above 120km/h, and more than 31,000 Powercor and CitiPower customers were without power shortly after 4pm. We don't have an overnight update, so check Powercor's outage tracker if you're heading west. The Beyond the Valley festival, near Geelong, was due to open at 6am today.",
'{{SCI_1_FLAG}}': '✈️ ATMOSPHERE',
'{{SCI_1_HEADLINE}}': 'Jet Fuel Is Leaving a Sulfur Layer High Above the Northern Hemisphere',
'{{SCI_1_SUMMARY}}': 'A decade of measurements from research flights shows planes have pushed sulfur dioxide in the northern lower stratosphere to more than five times its usual background level. Near the ground the gas lasts only days, but up there it lingers for weeks and forms tiny particles that scatter sunlight. Aviation adds an estimated 44,000 to 99,000 tons of sulfur a year, compared with about 110,000 from natural sources. The study, led by a scientist at US agency NOAA, is in the journal PNAS.',
'{{INSIGHT_TITLE}}': 'Would Your Workshop Restart Safely After a Power Cut? Have AI Draft a One-Page Restart Sheet',
'{{INSIGHT_BODY}}': "More than 31,000 customers in Victoria's west lost power yesterday, and the risky moment is often when it comes back. Machines left switched on can start by themselves, and half-finished jobs can be ruined. Walk around the workshop with your phone and dictate what's there: compressors, extraction, heaters, chargers, roller doors, the alarm, the internet. Then ask your AI tool: 'Turn this into a one-page power-cut sheet with two lists, what to switch off when the power goes out and the order to turn things back on. Mark anything where you need the manufacturer's manual or an electrician to confirm the step, and don't guess.' Check every line against the manuals and with the person who runs the machine, because AI doesn't know your switchboard or your gear. Add phone numbers for your electricity distributor and your electrician, print it, and stick it beside the switchboard. A sheet saved on the office computer won't help when the office computer is off.",
'{{FACT_1}}': 'Eastern Kiribati skipped 31 December 1994 altogether. The country moved the International Date Line, so Friday 30 December was followed by Sunday 1 January. Its Line Islands are now among the first places to see each new year.',
'{{FACT_2}}': "Escape artist Harry Houdini made one of Australia's first powered flights, at Diggers Rest, north-west of Melbourne, on 18 March 1910.",
'{{FACT_3}}': 'When a cool change hit Melbourne on 25 January 2019, the Bureau of Meteorology said the temperature fell 12 degrees in seven minutes.',
'{{JOKE_SETUP}}': "Why was the candle maker the only small business owner not cursing yesterday's power cuts?",
'{{JOKE_PUNCHLINE}}': 'The lights went out and the glowing reviews came in.',
'{{CLOSING_QUOTE}}': '"The best thing one can do when it is raining, is to let it rain."',
'{{CLOSING_ATTR}}': '— Henry Wadsworth Longfellow, The Birds of Killingworth',
'{{CLOSING_MESSAGE}}': "Happy Wednesday, Liall. Yesterday's heat has made way for about 21 degrees and maybe a shower, so it's a good day for the jobs you put off. Take five minutes to check the yard for anything the wind loosened. If you'd rather sit down, the Boxing Day Test is set for a tense final day at the MCG: Australia resumes on 4-233, leading New Zealand by 87, with Steve Smith on 64. New Year's Eve is tomorrow, and public transport is listed as free from 6pm if you're heading into the city.",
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
