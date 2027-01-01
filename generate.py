#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Saturday, 2 January 2027',
'{{WEATHER_1}}': 'SAT 2 JAN · 🌤️ Mostly sunny, 12 to 24°C',
'{{WEATHER_2}}': 'SUN 3 JAN · ⛅ Partly cloudy, 13 to about 24°C',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'MON 4 JAN · ⛅ Mild, about 24°C',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'TUE 5 JAN · 🌡️ Warmer, high 20s or more',
'{{WEATHER_5}}': 'WED 6 JAN · ☀️ Possibly low 30s',
'{{WEATHER_ALERT}}': "A mild, mostly dry weekend, with morning fog possible in places today. It looks like warming up from Tuesday, but the long-range sites disagree widely: Tuesday's top ranges from 26°C to 36°C depending on who you ask. (We couldn't open the live forecast pages, so these figures come from search results. Monday to Wednesday are commercial sites' numbers for Melbourne, so treat them as a rough guide. Check the Bureau before planning outdoor work, and the CFA before any hot work.)",
'{{WORLD_1_FLAG}}': '🇺🇸 USA · IRAN',
'{{WORLD_1_HEADLINE}}': "Trump Says 'Nothing Imminent' on Iran, but Won't Rule Out Strikes",
'{{WORLD_1_SUMMARY}}': 'Speaking in Florida on New Year\'s Eve, President Trump played down reports that he was close to restarting major strikes on Iran. He still accused Tehran of "misbehaving" and said he wouldn\'t give advance warning of an attack. Shipping remains in danger: Iranian naval forces say four oil tankers exploded after hitting mines near the Strait of Hormuz, according to Al Jazeera.',
'{{WORLD_1_URL}}': 'https://cnn.com/2026/12/31/politics/trump-iran-attack-strike',
'{{WORLD_2_FLAG}}': '🇨🇭 SWITZERLAND',
'{{WORLD_2_HEADLINE}}': "Swiss President Tells Bar Fire Families They Have a 'Right to Justice'",
'{{WORLD_2_SUMMARY}}': "About 500 people gathered yesterday to mark a year since the New Year's fire at a bar in the ski resort of Crans-Montana, which killed 41 people and injured 115. More than half of those who died were under 18. Seventeen people are under formal investigation, including the bar's owners and the local mayor, but a trial is still many months away. Officials have admitted the bar had not had its yearly safety inspection since 2019.",
'{{WORLD_2_URL}}': 'https://www.aol.co.uk/articles/crans-montana-bereaved-justice-says-134901000.html',
'{{ECON_1_FLAG}}': '⛽ OIL · FUEL',
'{{ECON_1_HEADLINE}}': 'Oil Finishes 2026 Above US$90, but Melbourne Wholesale Diesel Has Eased',
'{{ECON_1_SUMMARY}}': "Brent crude settled at US$90.33 a barrel on 31 December, up about 7% in a day on fears of new US strikes on Iran. That late jump may not have reached local prices yet. Melbourne's wholesale diesel price fell from 221.2 to 215.9 cents a litre between Monday and yesterday, while wholesale unleaded crept up to 193.8. At the pump, price-tracking sites put Melbourne averages at about 241 to 245 for diesel and 202 to 204 for unleaded. Diesel was as low as 218.8 at one Truganina servo, so it pays to compare before you fill up.",
'{{ECON_1_URL}}': 'https://mansfield.energy/2026/12/31/oil-prices-jump-6-on-the-final-day-of-2026/',
'{{ECON_2_FLAG}}': '🇦🇺 ECONOMY · 2027 OUTLOOK',
'{{ECON_2_HEADLINE}}': 'Economists Tip a Tough 2027, but Most Expect Australia to Dodge a Recession',
'{{ECON_2_SUMMARY}}': "Year-ahead forecasts reported over the break have growth slowing to around 1% by the middle of the year, and say one quarter of shrinkage wouldn't be a surprise. The big banks disagree on interest rate relief: NAB expects four cuts starting in May, while the Commonwealth Bank expects two, in August and November. For a small business, the safer plan is to budget on today's rates for at least the first half of the year, and treat any cut as a bonus.",
'{{TECH_1_FLAG}}': '🤖 AI · NEW MODEL',
'{{TECH_1_HEADLINE}}': "Musk's Grok 5 Arrives in Beta, Pitched at Office Work and Coding",
'{{TECH_1_SUMMARY}}': "Grok 5 opened to a limited group on 31 December: subscribers on the top 'Ultra' plan and testers who apply. Independent testing firm Artificial Analysis reportedly ranks it behind the best models from Anthropic and OpenAI overall, but it is cheap to run for what it does. There's no need to rush in, though more competition on price usually helps small users. (For transparency, this briefing is put together by Claude, which is made by Anthropic, one of Grok's rivals.)",
'{{TECH_1_URL}}': 'https://www.datacamp.com/blog/grok-5',
'{{TECH_2_FLAG}}': '🇨🇳 AI · REGULATION',
'{{TECH_2_HEADLINE}}': 'China Drafts a Law That Could Order Runaway AI Destroyed',
'{{TECH_2_SUMMARY}}': "The 81-article draft, published on New Year's Eve, would let regulators shut down or dismantle AI systems that escape human control or cause deaths. Fines could reach 10 million yuan, about US$1.5 million. It would also cover foreign companies offering AI to people in China. Companies would mostly assess their own safety, because the draft doesn't require independent testing before release. It is only a proposal for now, and is reported to be open for comment until 29 January.",
'{{ROBOT_1_FLAG}}': '🇩🇪 CONSTRUCTION ROBOTS',
'{{ROBOT_1_HEADLINE}}': 'Four-Legged Building Robot Heads for Real German Worksites This Year',
'{{ROBOT_1_SUMMARY}}': "European company All3 plans to put its Mantis robot to work on commercial building sites in Germany, with construction on the first project due to start by the end of March. The electric, four-legged machine is designed to lift, install, inspect and finish building parts that All3's own robotic factories make. Earlier reports put its payload at 100 kg and its reach at 4 metres. The claims come from the company, and we found no independent results from a live site yet, so this is the year it has to prove itself.",
'{{ROBOT_1_URL}}': 'https://roboticsandautomationnews.com/2027/01/01/all3-launches-with-a-plan-that-could-make-2027-the-year-robots-take-over-the-construction-industry/109611/',
'{{AUS_1_HEADLINE}}': 'Booked Your Car In Online? mycar, Smiggle and Peter Alexander Report Data Theft',
'{{AUS_1_SUMMARY}}': "Tyre and service chain mycar says names, contact details and partial card numbers were accessed for some customers who booked online. It says no full card numbers were taken and in-store bookings weren't affected. Smiggle and Peter Alexander say first names and email addresses were taken, plus surnames and mobile numbers where customers gave them. If you or the business has used any of them, be wary of texts or emails about a booking, refund or order.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2027-01-01/smiggle-peter-alexander-hacks-customer-data-taken/107549748',
'{{AUS_2_HEADLINE}}': "Man Arrested After a Woman Is Killed in a Roadside Attack in WA's Wheatbelt",
'{{AUS_2_SUMMARY}}': "A second woman was seriously injured in the attack, which happened between Wagin and Dumbleyung at about 11am on New Year's Day. Police described it as random and said the women did not know the man. A search involving about 100 officers ended with the arrest of a 37-year-old near Darkan at about 8.30pm. No charges had been reported when this was written.",
'{{VIC_1_HEADLINE}}': 'Half-Price Train, Tram and Bus Fares Have Ended',
'{{VIC_1_SUMMARY}}': "Full fares are back across Victoria from today. The most an adult will pay is $8.40 a day on weekends and public holidays, and $11.60 on weekdays from Monday, up 20 cents on the old full-price cap. Concession caps are half that. Under-18s still travel free, and eligible seniors keep free weekend travel. If you or your crew commute by train, a full five-day week now costs up to $58.",
'{{SCI_1_FLAG}}': '🦠 BIOLOGY',
'{{SCI_1_HEADLINE}}': "Even Dead Bacteria Can Shift a Cell's Body Clock",
'{{SCI_1_SUMMARY}}': "Light and darkness set our daily rhythms, but University of California, Santa Cruz researchers have found that common bacteria can nudge them too. They stumbled on it: heat-killed bacteria, added to an experiment as a harmless comparison, shifted the clocks inside mouse cells. Later tests moved the timing by hours. The work, published in Science Advances, used cells and thin slices of tissue. It hasn't been tested in live animals or people, so it can't be blamed for your sleep-in just yet.",
'{{INSIGHT_TITLE}}': "Thieves Can't Steal What You've Deleted: Have AI Draft a Keep-or-Bin List for Old Customer Records",
'{{INSIGHT_BODY}}': "Three more retailers have just told customers their details were stolen. Most small businesses are sitting on the same sort of thing: years of old quotes, site contacts, licence photos and card details scribbled on booking forms. January is a good time to thin it out. Don't upload the records themselves. Just describe them to an AI tool: 'I run a small Victorian trades business. Here are the types of records we hold and where they live. Draft a table showing what each is for, how long we may need to keep it, and what we could safely delete.' As a starting point, most tax records need to be kept for five years, while companies' financial records and many employee records need seven. Job, safety and warranty records may need longer. AI can get these rules wrong, so have your accountant check the list before anything goes in the bin. Then start with the easy wins, such as old licence photos and card numbers you have no reason to hold.",
'{{FACT_1}}': 'On this day in 1959 the Soviet Union launched Luna 1. It was meant to hit the Moon but missed by about 6,000 km, and became the first spacecraft to go into orbit around the Sun. It is still up there.',
'{{FACT_2}}': "The first known body clock experiment was done on a plant. In 1729 French scientist Jean-Jacques d'Ortous de Mairan shut one in a dark cupboard and found its leaves kept opening and closing on a daily rhythm without sunlight.",
'{{FACT_3}}': "Jelly made with fresh pineapple won't set, because an enzyme called bromelain chops up the gelatine. Tinned pineapple works fine, because the heat used in canning destroys the enzyme.",
'{{JOKE_SETUP}}': 'Why does the piano tuner always ease into January?',
'{{JOKE_PUNCHLINE}}': "He refuses to start the year on a flat note.",
'{{CLOSING_QUOTE}}': '"Live in the sunshine, swim the sea, drink the wild air\'s salubrity."',
'{{CLOSING_ATTR}}': '— Ralph Waldo Emerson, Merlin\'s Song',
'{{CLOSING_MESSAGE}}': "It's the first Saturday of 2027, Liall, mostly sunny and about 24 degrees. That's good weather for the beach, the barbecue or doing nothing much at all. If you're making a dessert, go for the tinned pineapple. Enjoy the weekend.",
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
