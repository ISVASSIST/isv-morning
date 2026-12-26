#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Sunday, 27 December 2026',
'{{WEATHER_1}}': 'SUN 27 DEC · 🌦️ Shower or two, then clearing, 25 to 27°C',
'{{WEATHER_2}}': 'MON 28 DEC · 🌤️ Mostly dry and warm, 26 to 30°C by the bay',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'TUE 29 DEC · 🔥 Very hot, high 30s',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'WED 30 DEC · 🌦️ Cool change, low 20s, showers possible',
'{{WEATHER_5}}': "THU 31 DEC · ☁️ Cool New Year's Eve, about 18 to 20°C",
'{{WEATHER_ALERT}}': "Tuesday is the day to plan around. Forecasts range from about 33°C at Frankston to 40°C at Melbourne Airport, so expect somewhere in the high 30s around Carrum Downs. A sharp cool change should follow, with Wednesday only in the low 20s. Check the CFA website late on Monday for any total fire ban before you plan hot work outdoors. (These figures blend published forecasts for Carrum Downs, Frankston and Melbourne. We couldn't load the Bureau's live page this morning and some may be a few days old, so check the BoM before you make plans.)",
'{{WORLD_1_FLAG}}': '🇺🇦 UKRAINE',
'{{WORLD_1_HEADLINE}}': 'Russia Hits Kyiv With Missiles Just After the Christmas Truce Ends',
'{{WORLD_1_SUMMARY}}': "Russian missiles and drones struck Kyiv a little over an hour after a 48-hour Christmas ceasefire expired, killing one person and wounding 13, according to Ukrainian officials. The attack cut power to parts of the capital, and Ukraine's grid operator reported outages in three other regions. The truce was the first of three planned holiday pauses, and each side accused the other of breaking it while it was in force.",
'{{WORLD_1_URL}}': 'https://www.aljazeera.com/news/2026/12/26/russian-missile-attack-hits-kyiv-after-christmas-truce-ends-says-mayor',
'{{WORLD_2_FLAG}}': '🇹🇩 CHAD',
'{{WORLD_2_HEADLINE}}': 'Boko Haram Attack Kills 56 Soldiers in Chad, Army Says',
'{{WORLD_2_SUMMARY}}': "Boko Haram fighters attacked a military patrol in the Lake Chad region, near the border with Niger, on Christmas Eve. Chad's army says 56 soldiers were killed and 145 wounded, with the area's commanding general among the injured. It also says more than 200 of the attackers were killed. Those figures haven't been independently verified. An attack on an army outpost in the same region in May killed 23 soldiers.",
'{{WORLD_2_URL}}': 'https://www.aljazeera.com/news/2026/12/26/chad-says-56-soldiers-killed-in-boko-haram-attack',
'{{ECON_1_FLAG}}': '⛽ FUEL',
'{{ECON_1_HEADLINE}}': 'Diesel Tipped to Ease to the Low $2.40s for the Summer Road Trip',
'{{ECON_1_SUMMARY}}': "The NRMA expects average diesel prices to slip to the low 240s in cents a litre this week as wholesale prices fall, while regular unleaded sits in the low to mid 190s. In Melbourne, one price tracker had diesel averaging 243.5 cents, with the cheapest at 222.9 cents in Keysborough, not far from Carrum Downs. That gap is worth about $16 on an 80-litre tank. The RACQ warns that a small rise in global oil prices could reach the bowser around the end of the year, so there's no harm in filling up before you go back to work.",
'{{ECON_1_URL}}': 'https://www.abc.net.au/news/2026-12-26/summer-travel-fuel-prices-domestic-international-travel/107523146',
'{{ECON_2_FLAG}}': '🛍️ RETAIL · SPENDING',
'{{ECON_2_HEADLINE}}': 'Boxing Day Spending Tipped at $1.64 Billion, but Prices Are Rising Faster',
'{{ECON_2_SUMMARY}}': "The Australian Retail Council forecast up to $1.64 billion in sales yesterday, about 3.6% more than last year. With inflation running at 4.9%, that could still mean people took home fewer goods. Sydney's Pitt Street Mall was quiet early, though the ABC reported bigger crowds towards lunchtime. These are forecasts, and we haven't seen actual sales figures yet. For a trades business, it's a sign that customers are still spending but want value, so a quote that clearly shows what they're paying for should help in January.",
'{{TECH_1_FLAG}}': '🕶️ AI · PRIVACY',
'{{TECH_1_HEADLINE}}': 'Dutch Court Orders Meta to Stop Selling Its Smart Glasses Over Covert Filming',
'{{TECH_1_SUMMARY}}': "An Amsterdam court has ordered Meta to stop selling its smart glasses in the Netherlands. It found that they look so much like ordinary glasses, with a recording light that's easy to miss, that people can be filmed without knowing. The court also barred Meta from training its AI on recordings of people living there. It's an interim ruling, it applies only in the Netherlands, and Meta says it will appeal. The question it raises applies on any job site: would you know if someone was recording? There's more on that in today's business insight.",
'{{TECH_1_URL}}': 'https://www.cnbc.com/2026/12/24/dutch-court-meta-halt-sales-smart-glasses-netherlands.html',
'{{TECH_2_FLAG}}': '🤖 AI AGENTS',
'{{TECH_2_HEADLINE}}': 'When an AI Agent Buys the Wrong Thing, Who Pays? India Wants an Answer',
'{{TECH_2_SUMMARY}}': "India has opened a public consultation on how to regulate AI, including who is responsible when an AI agent goes beyond its instructions, makes a purchase nobody intended or is tricked by someone else. The 20-page paper suggests that responsibility should be traceable to whoever gave the agent its authority. It also lists sensible safeguards: permissions you can take back, a log of everything the agent does, human approval for big steps, and an off switch. It's a discussion paper, not a law, but that list is a handy checklist before you let any AI tool order materials or send invoices for you.",
'{{ROBOT_1_FLAG}}': '🦾 ROBOT TOUCH',
'{{ROBOT_1_HEADLINE}}': 'Soft Robot Fingertip Can Feel a Sticky Note and Pick Up a Strawberry Without Crushing It',
'{{ROBOT_1_SUMMARY}}': "University of Michigan researchers have built an inflatable robot fingertip called MoiréSkin. It has two finely striped layers with a camera behind them. When something presses on the skin the pattern shifts, which shows how hard the contact is. Changing the air pressure makes the fingertip softer or firmer. It detected a peanut weighing 0.67 grams that a comparison sensor missed, and it picked up a strawberry without crushing it. It's still lab work, and the team has yet to test how long it lasts. Durability is the big question for any workshop, because dust and grit are hard on soft sensors.",
'{{ROBOT_1_URL}}': 'https://interestingengineering.com/ai-robotics/michigan-robot-skin-sticky-note-strawberries',
'{{AUS_1_HEADLINE}}': 'Rain Ends Day One at the MCG Early, With Australia in Trouble at 3-81',
'{{AUS_1_SUMMARY}}': "Only 29 overs were bowled in front of 83,620 people at the Boxing Day Test. New Zealand captain Tom Latham won the toss in his 100th Test and chose to bowl. Travis Head made 48 before becoming Kyle Jamieson's 100th Test wicket, which equalled Sir Richard Hadlee's record as the fastest New Zealander to get there. Steve Smith (14) and Cameron Green (4) resume today. Australia trails the series 1-0.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-26/australia-vs-new-zealand-boxing-day-test-live-updates-day-one/107534586',
'{{AUS_2_HEADLINE}}': 'Tribeca Loyal Holds a Narrow Lead on the First Night of the Sydney to Hobart',
'{{AUS_2_SUMMARY}}': "Tribeca Loyal was about one nautical mile ahead of Palm Beach XI off Jervis Bay at 11pm, with InfoTrack close behind, after the lead changed hands during the day. The wind was light early on after Sydney's wettest Christmas Day since 1887, but tougher conditions were forecast further south. Tribeca Loyal set the race record in 2017 as LDV Comanche. To beat it, a boat would need to finish by about 10:15pm tonight.",
'{{VIC_1_HEADLINE}}': "Melbourne to Hobart Race Called Off, Then Saved by a Switch to Tasmania's East Coast",
'{{VIC_1_SUMMARY}}': "Boats are due to leave Portsea at 11:30am today for a race that was briefly cancelled. The Ocean Racing Club of Victoria called off the Westcoaster because of a severe low forming off Tasmania's west coast, where boats risked being driven towards the rocks. Hours later it brought the race back on a safer course of similar length down the east coast. The fleet last went that way in 2007. It was the first time in the event's 54-year history that a wild weather forecast had forced a cancellation.",
'{{SCI_1_FLAG}}': '🐝 ANIMALS',
'{{SCI_1_HEADLINE}}': 'Healthy Bees Help Weakened Workmates Keep the Hive Cool',
'{{SCI_1_SUMMARY}}': "Honeybees cool the hive by fanning their wings. Researchers at Marquette University in the US tested groups of 10 bees, some of them impaired by antibiotics. Mixed groups that still had some healthy bees fanned about as well as fully healthy ones, partly because the healthy bees seemed to get the impaired ones fanning more. The team suspects there's a tipping point where too many weak members would drag the whole group down. Pesticides and herbicides are next to be tested. The study is in Proceedings of the Royal Society B, and Phys.org covered it yesterday.",
'{{INSIGHT_TITLE}}': 'Smart Glasses Look Like Ordinary Glasses: Have AI Draft a One-Page Recording Rule for Your Site',
'{{INSIGHT_BODY}}': "Cameras now come built into glasses, dashcams and AI note-taking apps, and plenty of small businesses have never said what's allowed. A one-page rule fixes that. Try this prompt: 'Draft a one-page recording rule for a small industrial workshop in Victoria. Cover phones, smart glasses, dashcams and AI meeting recorders. Say when recording is fine, when you must ask first, where it is banned, and who can share footage.' Then fill in your own details. Before-and-after job photos are usually worth keeping. Customers' parts, drawings and number plates may need permission first. Toilets and change areas are always off limits. Add one line for visitors to the sign-in sheet, and tell the crew why the rule exists, so it doesn't feel like a crackdown. AI can get the law wrong, and Victoria has its own rules on surveillance and recording conversations, so have someone qualified check the page before you rely on it.",
'{{FACT_1}}': 'The entrance to Port Phillip, known as the Rip, is about 3.5 km wide between Point Nepean and Point Lonsdale, but reefs on both sides cut the part ships can use to about 1 km.',
'{{FACT_2}}': 'The Boxing Day Test has been played at the MCG every year since 1980, except for 1989, when the ground hosted a one-day match between Australia and Sri Lanka instead.',
'{{FACT_3}}': 'Ukraine dropped 7 January as its official Christmas holiday in 2023, leaving 25 December as the only one. The January date comes from the old Julian calendar, which many Orthodox churches still follow.',
'{{JOKE_SETUP}}': "Why doesn't the beekeeper mind working through the Christmas break?",
'{{JOKE_PUNCHLINE}}': "He's got 40,000 staff, and not one of them has asked for Monday off.",
'{{CLOSING_QUOTE}}': '"I like work: it fascinates me. I can sit and look at it for hours."',
'{{CLOSING_ATTR}}': '— Jerome K. Jerome, Three Men in a Boat',
'{{CLOSING_MESSAGE}}': "Happy Sunday, Liall. Smith and Green are back at the crease this morning, and the Hobart-bound boats leave Portsea at 11:30am. Tomorrow is a public holiday in Victoria too, because Boxing Day fell on a Saturday, so there's still a day to go before Tuesday's heat. If anything outside needs doing, tomorrow looks like the day for it. Otherwise, take Jerome's advice and admire the work from a comfortable chair.",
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
