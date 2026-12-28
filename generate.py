#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Tuesday, 29 December 2026',
'{{WEATHER_1}}': 'TUE 29 DEC · 🔥 Total Fire Ban, 39 to 40°C, windy, late cool change',
'{{WEATHER_2}}': 'WED 30 DEC · 🌦️ Much cooler, 20 to 21°C, showers possible',
'{{WEATHER_2_CLASS}}': 'rain',
'{{WEATHER_3}}': "THU 31 DEC · 🌦️ Cool New Year's Eve, 19 to 20°C, showers possible",
'{{WEATHER_3_CLASS}}': 'rain',
'{{WEATHER_4}}': "FRI 1 JAN · ⛅ New Year's Day, mostly dry, about 21°C",
'{{WEATHER_5}}': 'SAT 2 JAN · 🌤️ Mostly dry and warmer, about 24°C',
'{{WEATHER_ALERT}}': "Today is a Total Fire Ban in the Central district, which includes Melbourne, Frankston and Carrum Downs, and fire danger is forecast as Extreme. CFA guidance is that outdoor welding, grinding and cutting aren't allowed on a ban day without a permit, so check the CFA's 'Can I or Can't I' page before any hot work. Expect strong northerlies, then a gusty late change. Thunderstorms are possible this afternoon and evening, and could bring damaging winds, so tie down anything loose in the yard. (These figures come from Bureau and WillyWeather forecasts found through search. We couldn't open the live pages, so check them before you lock in plans.)",
'{{WORLD_1_FLAG}}': '🇨🇺 CUBA · USA',
'{{WORLD_1_HEADLINE}}': 'US Strikes Military Sites in Havana, and Cuba Cuts Diplomatic Ties',
'{{WORLD_1_SUMMARY}}': "US forces hit a military facility and naval shipyard at the Port of Havana early on Monday, local time. President Trump says drones were being built there. Cuba called the attack unjustified, reported one person injured, ordered American diplomats out and asked for an emergency UN Security Council meeting. Officials told CBS News no more strikes were planned, but Trump warned of a much more severe attack if Cuba retaliates. China, Russia and Mexico were among those condemning it. This is moving quickly, so details may have changed.",
'{{WORLD_1_URL}}': 'https://www.npr.org/2026/12/28/nx-s1-6093249/trump-cuba-us-strike',
'{{WORLD_2_FLAG}}': '🇷🇸 SERBIA',
'{{WORLD_2_HEADLINE}}': "Chemistry Professor Wins Serbia's Presidency in a Landslide",
'{{WORLD_2_SUMMARY}}': "A follow-up to yesterday's edition: Radomir Saicic, the candidate backed by Serbia's student movement, won about 85% of the vote in the early official count. Socialist leader Ivica Dacic was well behind on about 8.5%, so there's no need for a runoff. Turnout was only about 33%, with former president Aleksandar Vucic's party boycotting the vote. The presidency has limited powers, and Saicic says he'll be a president for everyone.",
'{{WORLD_2_URL}}': 'https://www.euronews.com/2026/12/28/student-movement-backed-radomir-saicic-wins-serbian-presidency-vows-to-be-president-for-al',
'{{ECON_1_FLAG}}': '⛽ OIL · FUEL',
'{{ECON_1_HEADLINE}}': 'Oil Jumps Above US$91 on the Cuba Strikes, Then Falls Back',
'{{ECON_1_SUMMARY}}': "Brent crude briefly passed US$91 a barrel after the strikes, then dropped to about US$87.58, slightly lower on the day. Cuba produces very little oil, so traders are watching the Middle East more closely. In Melbourne, FuelRadar had regular unleaded averaging 200.4 cents a litre yesterday, up from 198.9 the day before, and diesel at 244.8. The cheapest of both was still in Keysborough, at 179.9 and 222.9. The strikes alone don't look like a reason to rush out and fill up.",
'{{ECON_1_URL}}': 'https://www.cnbc.com/2026/12/28/oil-futures-stabilize-after-spike-following-us-strike-on-cuba.html',
'{{ECON_2_FLAG}}': '🧾 SMALL BUSINESS · STARTS FRIDAY',
'{{ECON_2_HEADLINE}}': 'Federal Government Invoices Move to a 10-Business-Day Limit on 1 January',
'{{ECON_2_SUMMARY}}': "This was announced earlier, but it takes effect this Friday. Federal departments will have up to 10 business days to pay eligible supplier invoices, whatever format they're sent in. The current limits are generally five calendar days for eligible eInvoices and 20 for other eligible invoices. If you email PDFs you could be paid sooner, but if you use eInvoicing the limit gets longer. It covers federal departments and similar agencies, not state government, councils or private customers. An invoice with mistakes can still hold up payment.",
'{{TECH_1_FLAG}}': '🎭 AI · SCAMS',
'{{TECH_1_HEADLINE}}': "A Cairns Car Dealer's Phone Number Leads Back to a Deepfake Lawyer",
'{{TECH_1_SUMMARY}}': "The ABC looked into videos of a British 'lawyer' offering to make demerit points disappear for cash. He doesn't exist: the videos were an AI deepfake. The scheme used the same phone number as a fake TikTok account posing as a real Cairns dealer, Downsy's Cars. The owner had nothing to do with it, but fielded 30 to 40 calls over three months about cars he wasn't selling. Any small business could have its name borrowed this way, and today's business insight covers a quick check.",
'{{TECH_1_URL}}': 'https://www.abc.net.au/news/2026-12-28/car-salesman-unknowingly-linked-to-demerit-points-scam/107397856',
'{{TECH_2_FLAG}}': '🔓 AI · SECURITY',
'{{TECH_2_HEADLINE}}': 'AI Company Mistral Tells Users About a Break-In Seven Weeks Later',
'{{TECH_2_SUMMARY}}': "French AI company Mistral says an unknown outsider got into a limited number of the temporary online workspaces used by its Vibe assistant. They were created on 3 and 4 November, but affected users were only emailed on 24 December. Code, uploaded files, chat history and any stored passwords may have been exposed, though Mistral hasn't confirmed what was taken, if anything. The practical lesson is to keep passwords and customer files out of AI tools unless they really need them, and to change any password you've already shared.",
'{{ROBOT_1_FLAG}}': '🦾 HUMANOIDS · REALITY CHECK',
'{{ROBOT_1_HEADLINE}}': "Kawasaki's Boss Calls the Factory Humanoid Race 'Almost Meaningless'",
'{{ROBOT_1_SUMMARY}}': "Kawasaki Heavy Industries chief Yasuhiko Hashimoto told the Financial Times there's 'not a single example yet' of humanoids doing actual work in mass production. He argues they can't beat machines built for one job. Kawasaki sells those machines, so he has a stake in the argument, but it also makes its own humanoid, Kaleido, aimed mainly at disaster response. It's a useful counterpoint to yesterday's story about UBTECH's 5,000th robot. For a small shop, a robot that does one task well is still the more realistic buy.",
'{{ROBOT_1_URL}}': 'https://en.fnnews.com/news/202612281035093384',
'{{AUS_1_HEADLINE}}': 'Far North Queensland on Flood Watch as a Tropical Low Reaches the Coast',
'{{AUS_1_SUMMARY}}': "Tropical Low 04U was forecast to cross the coast between Cape Melville and Cooktown. The Bureau no longer expects it to become a cyclone, but warned of damaging winds and possible life-threatening flash flooding, with 200 to 300mm of rain possible in places north of Cape Tribulation. When this was written, we hadn't seen reports of serious damage.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-28/cape-york-tropical-low-04u/107539260',
'{{AUS_2_HEADLINE}}': 'Tribeca Loyal First Into Hobart After a Slow Race South',
'{{AUS_2_SUMMARY}}': "Anthony Bell's supermaxi took line honours yesterday in two days, five hours and 46 minutes, well outside the 2017 record of one day, nine hours. InfoTrack closed to within six nautical miles near Tasman Island, then stalled in light wind. The overall handicap winner is still to be decided as the smaller boats come in.",
'{{VIC_1_HEADLINE}}': 'Western Victoria Shuts Down for a Catastrophic Fire Danger Day',
'{{VIC_1_SUMMARY}}': "Catastrophic conditions are forecast today for the Wimmera, Mallee and South West, with gusts of up to 100km/h possible in the south-west. Parks there are closed, and V/Line has cancelled services on the Swan Hill, Ararat and Warrnambool lines. The Beyond the Valley festival, west of Geelong, has scrapped its first two days and now opens tomorrow. Twelve homes have already been lost in last week's fires around Dereel, south of Ballarat. Keep the VicEmergency app handy if you're travelling.",
'{{SCI_1_FLAG}}': '🧲 PHYSICS',
'{{SCI_1_HEADLINE}}': 'Scientists Use a Single Atom to Check a Giant Magnet',
'{{SCI_1_SUMMARY}}': "Researchers at the University of Granada in Spain trapped one electrically charged calcium atom, cooled it with a laser, and used the light it gave off to track the strength of a 7-tesla superconducting magnet. That's more than twice the strength of a typical high-end hospital MRI. This magnet is chilled without liquid helium, which is expensive and can be hard to get. Its field drifted by only about three parts per billion an hour, similar to a helium-cooled magnet used at CERN. The work is in Review of Scientific Instruments.",
'{{INSIGHT_TITLE}}': 'Could Someone Be Pretending to Be Your Business? Set Up a 10-Minute Monthly Check',
'{{INSIGHT_BODY}}': "The Cairns car dealer in today's tech news found out about his impersonator because strangers kept asking about cars he didn't have. You can get ahead of that. Once a month, search your business name, phone number and ABN on Google, Facebook, TikTok and Marketplace, and look for pages, ads or numbers that aren't yours. Save a screenshot and the link of anything suspicious before you report it, because fake pages can vanish. Then let AI handle the writing. Try: 'Draft a short report to the platform saying this account is impersonating my business, and a two-line notice for my customers listing our only real phone number, email and website.' Leave customer details out of the prompt, and check every number before you post. It also helps to list your official contact details on your website and quotes, and to tell customers you'll never change your bank details by text or email alone. If money has changed hands, the customer should ring their bank first, then report it to ReportCyber and Scamwatch.",
'{{FACT_1}}': "One of the pioneers of refrigeration was a Geelong newspaperman. James Harrison, who founded the Geelong Advertiser, built an ice-making machine in the 1850s and patented his system in 1856.",
'{{FACT_2}}': "Cuban cigar factories have a tradition of 'lectores', people who read newspapers and novels aloud to the workers as they roll. It dates back to the 1860s.",
'{{FACT_3}}': "Evaporating a litre of sweat takes more than five times as much heat as warming a litre of icy water to boiling point, which is why sweating cools you so well.",
'{{JOKE_SETUP}}': "Why is the glassblower the only tradie not complaining about today's 39 degrees?",
'{{JOKE_PUNCHLINE}}': 'In his workshop, that counts as the cool change.',
'{{CLOSING_QUOTE}}': '"Heat, ma\'am! It was so dreadful here, that I found there was nothing left for it but to take off my flesh and sit in my bones."',
'{{CLOSING_ATTR}}': '— Sydney Smith, English clergyman and wit',
'{{CLOSING_MESSAGE}}': "Happy Tuesday, Liall. Sydney Smith would have understood today's forecast. Get the outdoor jobs done early or leave them until tomorrow, when it should be about 20 degrees. The Boxing Day Test is a good excuse to stay inside: New Zealand resumes on 7-346, leading Australia by 118, with Tom Blundell on 111. Drink plenty of water, check on anyone who struggles in the heat, and hang on for the cool change.",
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
