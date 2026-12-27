#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Monday, 28 December 2026',
'{{WEATHER_1}}': 'MON 28 DEC · ☀️ Mostly sunny and hot, low to mid 30s',
'{{WEATHER_2}}': 'TUE 29 DEC · 🔥 Very hot and windy, about 39°C, evening change',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'WED 30 DEC · 🌦️ Much cooler, 20 to 21°C, shower or two',
'{{WEATHER_3_CLASS}}': 'rain',
'{{WEATHER_4}}': "THU 31 DEC · 🌦️ Cool New Year's Eve, about 18°C, showers possible",
'{{WEATHER_5}}': "FRI 1 JAN · ☁️ Cool New Year's Day, about 19°C",
'{{WEATHER_ALERT}}': "Tomorrow is the day to plan around. The Bureau's page for nearby Seaford shows 39°C, with strong northerlies before a cool change due late afternoon or evening. Fire danger in the Central district, which includes Melbourne, was forecast as High. We hadn't found a total fire ban declared for Tuesday when this was written, but bans are usually announced the afternoon before, so check the CFA website this evening before planning any outdoor hot work. (These figures blend forecasts for Seaford, Frankston and Melbourne found through search. We couldn't open the Bureau's live page, so check it before you lock in plans.)",
'{{WORLD_1_FLAG}}': '🇷🇸 SERBIA',
'{{WORLD_1_HEADLINE}}': 'Serbia Votes for a New President as the Student Movement Eyes the Top Job',
'{{WORLD_1_SUMMARY}}': "Polls have closed in Serbia's early presidential election, called after Aleksandar Vucic resigned. The favourite is Radomir Saicic, a 65-year-old chemistry professor with no political background, backed by the student movement that recently ended the Vucic government's long hold on power. He faces Socialist leader Ivica Dacic and businessman Bogoljub Karic, while Vucic's own party boycotted the vote. We hadn't seen a result when this was written. If nobody passes 50%, a runoff follows within 15 days.",
'{{WORLD_1_URL}}': 'https://www.pbs.org/newshour/world/serbia-votes-in-presidential-election-as-students-remove-parts-of-vucics-power-structure',
'{{WORLD_2_FLAG}}': '🇱🇧 LEBANON · ISRAEL',
'{{WORLD_2_HEADLINE}}': 'Israel Bombs the Bekaa Valley a Day After Killing a Top Hezbollah Commander',
'{{WORLD_2_SUMMARY}}': 'Israel launched a wave of air raids on eastern Lebanon yesterday, saying it was targeting Hezbollah facilities. On Saturday it killed a senior commander known as Abu Issa in a strike just south of Beirut, and Hezbollah has confirmed his death. It was reported as the closest strike to the capital since a ceasefire took effect in June. The worry now is whether Hezbollah hits back, which would put that ceasefire under more strain.',
'{{WORLD_2_URL}}': 'https://www.rte.ie/news/2026/1227/1604090-israel-hezbollah-commander-strike/',
'{{ECON_1_FLAG}}': '⛽ FUEL',
'{{ECON_1_HEADLINE}}': 'Melbourne Petrol Sits Just Under $2 as Wholesale Prices Creep Up',
'{{ECON_1_SUMMARY}}': "Regular unleaded averaged 198.9 cents a litre across Melbourne yesterday, according to price tracker FuelRadar, with diesel averaging 243.6. The cheapest of both was in Keysborough, not far from Carrum Downs: unleaded at 179.9 cents and diesel at 222.9. Melbourne's wholesale petrol price rose about 4 cents between 21 and 25 December, so the pump price could follow. Filling an 80-litre diesel tank at the cheapest price instead of the average saves about $16.50. Prices move during the day, so check before you drive over.",
'{{ECON_1_URL}}': 'https://fuelradar.com.au/fuel-prices/vic/melbourne',
'{{ECON_2_FLAG}}': '🔐 SMALL BUSINESS · CYBER',
'{{ECON_2_HEADLINE}}': 'Small Business Groups Get Up to $1.2 Million for Cyber Security Help',
'{{ECON_2_SUMMARY}}': "The federal government has announced funding partnerships with two industry bodies, the Council of Small Business Organisations Australia and the Australian Chamber of Commerce and Industry. They'll provide staff training, practical tools and guidance for small businesses. A cyber security standard and accreditation scheme designed for smaller operators is due to follow in 2027. Spread across the country, $1.2 million isn't much. The accreditation scheme is the part to watch, because bigger customers may one day ask suppliers for it.",
'{{TECH_1_FLAG}}': '💻 AI CODING',
'{{TECH_1_HEADLINE}}': 'AI Agents Wrote Most of the Photos Gallery on Your Windows 11 PC, Microsoft Says',
'{{TECH_1_SUMMARY}}': "Microsoft executive Jeff Teper says AI agents wrote most of the front end of the rebuilt Windows 11 Photos Gallery, now the default on hundreds of millions of PCs. It wasn't all smooth. The agents kept bringing back bugs that engineers had just fixed, so the team had them build an automatic test using 47,000 photos. People still approve updates before they ship on related products such as OneDrive. The claims are Microsoft's own, but the lesson about repeat mistakes is useful, and it's behind today's business insight.",
'{{TECH_1_URL}}': 'https://www.digitaltrends.com/computing/microsoft-ai-agents-coding-onedrive-sharepoint-windows-11/',
'{{TECH_2_FLAG}}': '📷 AI ON THE ROADS',
'{{TECH_2_HEADLINE}}': 'Two AI Cameras on a Perth Freeway Catch 2,631 Drivers in Two Weeks',
'{{TECH_2_SUMMARY}}': "Two fixed AI cameras on the Mitchell Freeway led to 2,631 fines in the first half of December, after a six-month caution period ended. That included 1,142 alleged phone offences, 876 for seatbelts and 613 for speeding. The software only flags a possible offence, and at least two people check the image before a fine goes out. That's a good model for any business: let AI do the sorting, and have a person make the call. In WA, a phone offence costs at least $500 and three demerit points.",
'{{ROBOT_1_FLAG}}': '🦾 HUMANOIDS · FACTORY',
'{{ROBOT_1_HEADLINE}}': "China's UBTECH Builds Its 5,000th Industrial Humanoid, a Year After Its 1,000th",
'{{ROBOT_1_SUMMARY}}': "UBTECH marked the milestone on Saturday at its plant in Liuzhou, where the 5,000th robot, a Walker S3, ran on stage to collect a staff badge. The factory is designed to build more than 10,000 a year. Two things to keep in mind: the total includes wheeled models as well as walking ones, and UBTECH hasn't said how many are actually working paid shifts. Building them is clearly getting faster. Whether they earn their keep on the factory floor is still an open question.",
'{{ROBOT_1_URL}}': 'https://nglobenews.com/en/article/china-ubtech-5000th-industrial-humanoid-walker-s3-liuzhou-2026-12-26',
'{{AUS_1_HEADLINE}}': 'Queensland Police Officer Dies After a Foot Chase on Boxing Day',
'{{AUS_1_SUMMARY}}': 'The officer is believed to have had a medical episode while chasing a 20-year-old man who ran from Beaudesert police station, south of Brisbane, and died at the scene. The man was arrested and later released without charge. Investigations are continuing, including into an earlier hit-and-run in the town that injured a 17-year-old boy.',
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-27/qps-officer-dies-medical-episode-chasing-suspect/107538814',
'{{AUS_2_HEADLINE}}': 'New Zealand 3-109 at the MCG, Trailing Australia by 119',
'{{AUS_2_SUMMARY}}': "Australia was bowled out for 228 on day two of the Boxing Day Test. Captain Pat Cummins top-scored with 58, and Rachin Ravindra took 4-14. New Zealand's openers put on 56 before Australia fought back late, with Scott Boland removing Devon Conway. Ravindra and Michael Rae resume at 10:30am. Australia needs to win to level the series.",
'{{VIC_1_HEADLINE}}': 'Catastrophic Fire Danger Forecast for the Wimmera and Northern Mallee Tomorrow',
'{{VIC_1_SUMMARY}}': "The CFA is urging people in those areas to leave by tonight. Deputy Chief Officer Scott Purdy says the safest option is simply not to be there. Temperatures could reach the mid 40s in the west and north-west, with strong, dry winds and a gusty westerly change in the afternoon. The South West, North Central and Northern Country districts, and the rest of the Mallee, were forecast as Extreme. If you're heading that way for the break, check the VicEmergency app before you leave.",
'{{SCI_1_FLAG}}': '🔬 HUMAN BODY',
'{{SCI_1_HEADLINE}}': 'The Womb May Not Be Completely Dark After All',
'{{SCI_1_SUMMARY}}': "Researchers at the University of Waikato in New Zealand used a computer model to send a billion packets of simulated light through skin, fat and muscle. In bright midday sun on a bare belly, they calculated that a faint glow of about 0.14 lux could reach the womb, almost all of it red. That's roughly moonlight level, and even a thin shirt cuts it right back. Nobody has measured this in a real pregnancy, and the study doesn't show what a baby can see. It's in the Journal of the Royal Society Interface.",
'{{INSIGHT_TITLE}}': 'AI Keeps Making the Same Mistake? Give It a Corrections List',
'{{INSIGHT_BODY}}': "Microsoft's AI agents kept bringing back bugs that had already been fixed. You may have seen a small version of this: you tell a chatbot to stop calling your quotes 'estimates', and next week it's doing it again. Many AI tools don't reliably carry a correction from one chat to the next. The fix is a corrections list. Open a document and add one line each time you fix something, such as 'Always show GST separately', 'Never promise a completion date' or 'We say quote, not estimate'. Paste it in at the start of each job, or save it in the tool's custom instructions if it has them. Then finish with: 'Check your draft against every line on this list and tell me which ones you had to fix.' Keep it to about 20 lines, and read the result yourself before it goes out, because AI can miss its own errors. The same list also makes a handy cheat sheet for a new person in the office.",
'{{FACT_1}}': 'In December 1970, Victoria became the first place in the world to make wearing a seatbelt in a car compulsory. The rest of Australia followed within a few years.',
'{{FACT_2}}': "'Vampire' is one of the few English words usually traced back to Serbian. It spread across Europe in the 1700s after reports of supposed vampires in Serbian villages.",
'{{FACT_3}}': 'Hold a bright torch against your hand and it glows red because your blood absorbs most of the blue and green light, while red light passes through more easily.',
'{{JOKE_SETUP}}': 'Why does the clock repairer always put his hand up to work the public holiday?',
'{{JOKE_PUNCHLINE}}': "It's the only day he gets double time.",
'{{CLOSING_QUOTE}}': '"Summer afternoon—summer afternoon; to me those have always been the two most beautiful words in the English language."',
'{{CLOSING_ATTR}}': '— Henry James, as recalled by Edith Wharton',
'{{CLOSING_MESSAGE}}': "Happy Monday, Liall, and it's a public holiday in Victoria, so there's no rush. The cricket resumes at 10:30am, and the first yachts are expected in Hobart this afternoon, with Tribeca Loyal about 11 nautical miles ahead of InfoTrack at 4am. It'll be hot today and hotter tomorrow, so do anything outdoors early, then find some shade and enjoy one of Henry James's summer afternoons.",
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
