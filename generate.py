#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Thursday, 31 December 2026',
'{{WEATHER_1}}': "THU 31 DEC · 🌦️ New Year's Eve, 12 to 20°C, a shower or two",
'{{WEATHER_2}}': "FRI 1 JAN · ☁️ New Year's Day, 12 to 21°C, mostly cloudy",
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'SAT 2 JAN · 🌤️ Mostly sunny, 11 to 24°C',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'SUN 3 JAN · 🌤️ Sunny intervals, about 23 to 25°C',
'{{WEATHER_5}}': 'MON 4 JAN · 🌤️ Sunny intervals, about 23 to 24°C',
'{{WEATHER_ALERT}}': "Cool and mostly cloudy for the last day of the year, with showers possible, including this afternoon. AAP reports Melbourne should be about 15°C at midnight, so take a jacket if you're watching the fireworks. We couldn't confirm today's fire restrictions, so check the CFA website before any outdoor hot work. (These figures come from WillyWeather, Met Office and news reports found through search, and some are a day or two old. We couldn't open the live pages, so check the Bureau before you lock in plans.)",
'{{WORLD_1_FLAG}}': '🇺🇦 UKRAINE · RUSSIA',
'{{WORLD_1_HEADLINE}}': 'New Year Truce Due to Start This Morning After 350 Prisoners Freed on Each Side',
'{{WORLD_1_SUMMARY}}': "A 48-hour ceasefire brokered by the US is due to begin at 8:01am Melbourne time today. It is the second of three planned holiday pauses. Russia and Ukraine each handed over 350 prisoners of war yesterday, the first part of a swap of about 1,400 people. It wasn't a quiet lead-in: President Zelenskyy says Russia fired about 55 missiles and nearly 350 drones just beforehand, cutting power in several regions. Both sides accused each other of breaking the Christmas truce.",
'{{WORLD_1_URL}}': 'https://www.aljazeera.com/news/2026/12/30/russian-attacks-on-ukraine-kill-at-least-one-trap-miners-underground',
'{{WORLD_2_FLAG}}': '🇺🇸 USA · CUBA',
'{{WORLD_2_HEADLINE}}': 'Trump Says US "Terms" Have Been Delivered to Cuba and Warns Patience Is Limited',
'{{WORLD_2_SUMMARY}}': "Two days after US jets hit a Havana shipyard, President Trump says Secretary of State Marco Rubio has handed over US terms and is in daily contact with Cuban officials. He has threatened an overwhelming attack if Cuba retaliates. Cuba's president says the country won't surrender, and CNN reports officials there are now less willing to make a deal. Democrats, who take control of the House next week, are angry that Congress wasn't consulted first.",
'{{WORLD_2_URL}}': 'https://www.cnbc.com/2026/12/30/us-cuba-attack-trump-un.html',
'{{ECON_1_FLAG}}': '⛽ OIL · FUEL',
'{{ECON_1_HEADLINE}}': 'Oil Drops About 2% as US Stockpiles Jump Unexpectedly',
'{{ECON_1_SUMMARY}}': "Brent crude was trading near US$87.30 a barrel overnight, down from above US$91 at one point on Tuesday. US crude stocks rose by about 5 million barrels last week, when analysts had expected a fall. Don't expect it at the bowser today, because pump prices usually lag. Wholesale prices in Melbourne yesterday averaged 193.0 cents a litre for unleaded and 219.9 for diesel. Recent retail averages were about 200 cents for unleaded and 245 for diesel, so it still pays to compare before you fill the ute.",
'{{ECON_1_URL}}': 'https://energynow.com/2026/12/oil-prices-fall-more-than-2-as-surging-u-s-crude-inventories-outweigh-middle-eastern-supply-risks/',
'{{ECON_2_FLAG}}': '🧾 COSTS · CHANGES TOMORROW',
'{{ECON_2_HEADLINE}}': 'Tolls and Passports Go Up Tomorrow, and Federal Invoices Move to 10-Day Payment',
'{{ECON_2_SUMMARY}}': "AAP reports that CityLink and West Gate Tunnel tolls rise from New Year's Day, and the federal home battery rebate shrinks by 16%. A 10-year adult passport goes from $422 to about $439, and applications lodged today should still get the old fee. If you invoice federal departments, new contracts from tomorrow must be paid within 10 business days once the work is accepted and a correct invoice is received. That is quicker than the usual 20 days, but slower than the five days eInvoices have been getting. Contracts already in place stay on the old terms.",
'{{TECH_1_FLAG}}': '🔓 AI · SECURITY',
'{{TECH_1_HEADLINE}}': "Hacker Used a Google Employee's Login to Steal Code for Two Gemini AI Models",
'{{TECH_1_SUMMARY}}': "Google's parent company, Alphabet, told US regulators an attacker got into a cloud testing environment on 24 and 25 December and copied code for two Gemini 4 models. It says it has found no sign that customer or user data was accessed, or that the models were tampered with. It didn't say how much code was taken. The lesson for a small business is that the break-in involved one person's login, over Christmas. Make sure two-step sign-in is on for your email, bank and accounting software before you switch off for the break.",
'{{TECH_1_URL}}': 'https://www.cnbc.com/2026/12/29/google-says-attacker-stole-code-of-gemini-ai-models-in-cyber-breach.html',
'{{TECH_2_FLAG}}': '🏛️ AI · REGULATION',
'{{TECH_2_HEADLINE}}': 'Five Big AI Bosses Agree to Front US Congress on Safety in February',
'{{TECH_2_SUMMARY}}': "Sam Altman (OpenAI), Sundar Pichai (Alphabet), Mark Zuckerberg (Meta), Elon Musk (SpaceX) and Dario Amodei (Anthropic) are due before a House committee on 9 February. Topics include AI safety, the market power of the biggest companies and possible national rules. Nothing changes for you now, but US rules could shape the tools that Australian businesses use. (For transparency, this briefing is put together by Claude, which Anthropic makes.)",
'{{ROBOT_1_FLAG}}': '🇨🇳 HUMANOIDS · ENTERTAINMENT',
'{{ROBOT_1_HEADLINE}}': "China's Agibot Unveils NORA, a Lifelike Humanoid Built to Perform, Not Lift",
'{{ROBOT_1_SUMMARY}}': "NORA is 174cm tall, weighs about 49kg and is designed to sing, dance and talk to crowds at theme parks, shopping centres and brand events. Agibot is better known for robots that work on factory lines, so this is a bet that entertainment could be another way to earn money from humanoids. For now it is only a concept. The company expects a commercial version in 2027 and hasn't announced a price.",
'{{ROBOT_1_URL}}': 'https://roboticsandautomationnews.com/2026/12/30/agibots-nora-humanoid-explores-a-new-business-for-robots-entertainment/109603/',
'{{AUS_1_HEADLINE}}': 'Rain Saves Australia as the Boxing Day Test Ends in a Draw',
'{{AUS_1_SUMMARY}}': "New Zealand were 1-27 chasing 201 when rain ended the match at the MCG yesterday. A win would have given them their first series victory in Australia since 1985-86. Nathan Smith took 6-77 as Australia were bowled out for 346 in their second innings. New Zealand still lead the three-match series 1-0, so the best Australia can do in Sydney is level it.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-30/australia-vs-new-zealand-boxing-day-test-live-updates-day-five/107543468',
'{{AUS_2_HEADLINE}}': "Sydney Faces a Wet New Year's Eve as Storms Line the East Coast",
'{{AUS_2_SUMMARY}}': "The Bureau gave Sydney a 90% chance of rain today, with 3 to 20mm and a top of 24°C. AAP reports the cloud may clear before the midnight fireworks but could hang over the 9pm show. Showers and storms are expected this afternoon from Cairns down to Sydney. Brisbane is heading for a humid 34°C, while Perth should be sunny and 33°C.",
'{{VIC_1_HEADLINE}}': 'Victoria to Review Jet Ski Rules After Two Swimmers Die at Altona',
'{{VIC_1_SUMMARY}}': "Walid Akoumi, 66, and a 16-year-old girl died after a jet ski with no one on board hit swimmers near Altona Pier on Monday. Premier Jess Wilson has ruled out a ban but wants tighter rules at busy beaches and stronger enforcement. Two men, aged 22 and 23, were interviewed and released while police investigate. If you're taking a jet ski out this summer, the current limit is 5 knots within 50 metres of swimmers and within 200 metres of shore.",
'{{SCI_1_FLAG}}': '📡 ASTRONOMY',
'{{SCI_1_HEADLINE}}': 'Australian Telescope Spots Two Giant Radio Bubbles Around a Nearby Galaxy',
'{{SCI_1_SUMMARY}}': "Researchers using data from the ASKAP radio telescope in Western Australia found two overlapping shells centred on a galaxy about 575 million light-years away. Each has a radius of roughly 372,000 light-years, several times the width of the Milky Way. They could help explain 'odd radio circles', faint rings in space that have puzzled astronomers. The leading idea is that old jets from the galaxy's black hole left the material behind and a later shock wave lit it up again. The team hasn't confirmed that the bubbles belong to that galaxy.",
'{{INSIGHT_TITLE}}': 'A Rejected Invoice Restarts the Clock: Have AI Check Yours Before You Hit Send',
'{{INSIGHT_BODY}}': "From tomorrow, federal departments on new contracts must pay within 10 business days, but the clock only starts once they've accepted the work and have a correct invoice. Many big private customers work much the same way: one missing order number and your invoice sits in a pile. Pick your three biggest customers and gather what each one wants on an invoice. It's usually in the purchase order, the contract or an old email knocking one back. Ask your AI tool: 'Turn this into a short invoice checklist for each customer, and mark anything that isn't clear.' Then, before you send the next one, take out any bank details, paste in the text and ask: 'Check this against the checklist. List anything missing or that doesn't match, and don't change any figures.' Check the totals, GST and bank details yourself, because AI can get sums wrong. Five minutes before you send can save weeks of chasing.",
'{{FACT_1}}': 'January is generally said to be named after Janus, the Roman god of doorways and beginnings. He was shown with two faces, one looking back and one looking forward.',
'{{FACT_2}}': 'Fireworks get their colours from metal compounds: strontium burns red, barium burns green and copper burns blue. A strong blue is known as one of the hardest colours to get right.',
'{{FACT_3}}': "In Spain, the New Year's Eve tradition is to eat 12 grapes at midnight, one for each strike of the clock, for good luck in the year ahead.",
'{{JOKE_SETUP}}': "Why is the calendar printer so relaxed on New Year's Eve?",
'{{JOKE_PUNCHLINE}}': 'His days are numbered, and that has always been the business model.',
'{{CLOSING_QUOTE}}': '"Ring out the old, ring in the new, ring, happy bells, across the snow."',
'{{CLOSING_ATTR}}': '— Alfred, Lord Tennyson, In Memoriam A.H.H.',
'{{CLOSING_MESSAGE}}': "Happy New Year's Eve, Liall. There's no snow in Carrum Downs, just 20 degrees and maybe a shower. If you're heading into the city tonight, public transport is free from 6pm until 6am. The 9:30pm fireworks can only be seen from the celebration zones at Docklands, Flagstaff Gardens and Kings Domain, and the midnight show goes off from rooftops across the CBD. If you're staying home, that's a fine way to finish the year too. See you in 2027.",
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
