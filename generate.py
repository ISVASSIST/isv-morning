#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Sunday, 29 November 2026',
'{{WEATHER_1}}': 'SUN 29 NOV · 🌦️ Showers easing, about 14-20°C, cool and breezy',
'{{WEATHER_2}}': 'MON 30 NOV · ☁️ Mostly cloudy and cool, about 11-17°C, slight chance of a shower',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'TUE 1 DEC · ☀️ Sunny and warming, about 11-26°C',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'WED 2 DEC · ☀️ Sunny and hot, about 17-31°C',
'{{WEATHER_5}}': 'THU 3 DEC · 🔥 Hot, about 17-34°C, the hottest day of the week',
'{{WEATHER_ALERT}}': "After yesterday's election-day storms, Sunday should be a cooler day with showers clearing, around 14 to 20°C. Monday stays mostly cloudy and cool with only a slight chance of a shower. Then summer arrives with a jump: Tuesday is sunny and mid-20s, Wednesday climbs to around 31°C and Thursday to around 34°C. That's a good drying run for outdoor coating work early in the week, but on Wednesday and Thursday watch surface temperatures, pot life and recoat windows, start early, and keep the crew hydrated. Forecasts were taken from WillyWeather and other providers because the BoM site couldn't be reached this morning, so check the BoM before planning around the hot days.",
'{{WORLD_1_FLAG}}': '🇦🇱 ALBANIA',
'{{WORLD_1_HEADLINE}}': 'Clashes in Tirana as Thousands Demand Albanian PM Edi Rama Resign',
'{{WORLD_1_SUMMARY}}': "Police clashed with thousands of protesters in Albania's capital, Tirana, on Saturday as they called for Prime Minister Edi Rama to step down, AP reported. Some protesters threw Molotov cocktails, rocks and wooden sticks and tried to smash street cameras and windows on government buildings, and police pushed them back with tear gas and water cannons. The Health Ministry said 30 people were hurt, including journalists and police officers. It's the latest in a long run of anti-government protests that began as the so-called Flamingo movement and grew with student demonstrations in September over education and living standards. In October the government brought in fines of up to 500,000 lek, about €5,500, for violence, looting or hiding your identity at protests. There's no sign Rama intends to resign.",
'{{WORLD_1_URL}}': 'https://abcnews.com/International/wireStory/clashes-erupt-albanias-capital-protesters-call-prime-minister-138495276',
'{{WORLD_2_FLAG}}': '🇸🇦 SAUDI ARABIA · YEMEN',
'{{WORLD_2_HEADLINE}}': 'Houthi Attacks Hit Saudi Oil Sites as Riyadh Steps Up Strikes on Yemen',
'{{WORLD_2_SUMMARY}}': "Yemen's Houthis have stepped up attacks on Saudi Arabia's oil industry, CNN reported. Saudi Arabia's Energy Ministry said a projectile hit a refinery in the southwestern Jazan region on Thursday, killing a Nepalese worker, injuring several others, starting a fire and temporarily stopping some operations. The Houthis also claimed an attack on Ras Tanura, the country's largest refinery and one of the world's biggest crude export terminals. The Saudi-led coalition said it shot down four drones there, and a shipping source told CNN loadings were suspended, though it's unclear if they've restarted. The Saudi-led coalition has hit back with strikes across Yemen. The fighting is a spillover from the US-Iran war, and it's one reason oil prices rose this week.",
'{{WORLD_2_URL}}': 'https://edition.cnn.com/2026/11/26/middleeast/houthi-saudi-oil-refinery-strike-satellite-imagery-intl',
'{{ECON_1_FLAG}}': '🛍️ RETAIL · BLACK FRIDAY',
'{{ECON_1_HEADLINE}}': 'Record $7.2 Billion Black Friday Weekend Tipped, but Fewer Australians Are Shopping',
'{{ECON_1_SUMMARY}}': "The Australian Retail Council and Roy Morgan expect a record $7.2 billion to be spent over the Black Friday to Cyber Monday sales, which run until tomorrow. That's up 5.5% on last year. But fewer people are taking part: about 5.8 million Australians plan to shop the sales, down from around six million last year, while planned spending per shopper is up 14.4% to $920. ARC's Fleur Brown says pressure on household budgets is pushing people to hold off on big purchases until they're discounted. Retailers aren't all confident, either: the share expecting holiday sales to fall has nearly doubled, from 8% last year to 15%. For trades, it's another sign that customers are shopping around harder and waiting for a deal, so clear quotes and fast follow-ups matter more than ever.",
'{{ECON_1_URL}}': 'https://www.retail.org.au/media/australians-sharpen-their-hunt-for-savings-with-record-7-2-billion-black-friday-weekend-tipped',
'{{ECON_2_FLAG}}': '⛽ FUEL · OIL',
'{{ECON_2_HEADLINE}}': 'Oil Posts Its First Weekly Rise of November as OPEC+ Meets Today',
'{{ECON_2_SUMMARY}}': "Brent crude settled at about US$95.44 a barrel on Friday, down 1.2% on the day but up about 3% for the week, its first weekly gain in November after three weeks of falls. Attacks on tankers and Middle East energy sites, including Saudi refineries, pushed prices up midweek. OPEC+ meets today (Sunday) and is expected to keep its production targets unchanged for the first quarter of 2027. Here, wholesale diesel and petrol prices fell every day last week, so pump prices may still drift a little lower over the next few days. But with crude now rising again, that relief may not last much longer, so it's worth filling the ute and any bulk tanks early in the week rather than waiting.",
'{{TECH_1_FLAG}}': '🤖 AI · CONSUMER LAW',
'{{TECH_1_HEADLINE}}': 'ACCC Warns Shoppers to Cap AI Agents and Double-Check What AI Tells Them',
'{{TECH_1_SUMMARY}}': "The ACCC used the Black Friday sales to warn Australians about letting AI research, compare and buy things for them. Before an AI agent buys anything, the regulator says you should check what personal information it can see, give it a spending cap and set clear points where it has to ask you first. ACCC chair Gina Cass-Gottlieb said AI tools can sound confident and still be wrong, give different answers at different times, be manipulated, and show scam products next to real ones. Buying through AI doesn't change your consumer guarantee rights. The ACCC also made the business side clear: companies are liable for misleading information or manipulative practices whether it comes from staff or an AI tool. If your business uses a chatbot or AI for quotes and enquiries, you're responsible for what it says.",
'{{TECH_1_URL}}': 'https://www.cyberdaily.au/digital-transformation/14506-black-friday-accc-urges-shoppers-to-think-twice-before-letting-ai-shop-on-their-behalf',
'{{TECH_2_FLAG}}': '⚖️ AI · OPENAI · APPLE',
'{{TECH_2_HEADLINE}}': 'OpenAI Countersues Apple, Accusing It of Stealing Trade Secrets and Pressuring Suppliers',
'{{TECH_2_SUMMARY}}': "OpenAI filed counterclaims against Apple in federal court in San Jose, California, on Friday, in the trade secrets case Apple started in July. Apple had accused OpenAI and two former employees of misusing its secrets. OpenAI now claims Apple got confidential information about OpenAI's unreleased devices through an employee who returned to Apple after about six months at OpenAI. It also says Apple pressured hardware suppliers, and that one supplier said it could no longer do planned work because of threats from Apple. Apple says it has found no evidence for the claims and calls them a transparent attempt to distract from its own lawsuit. These are allegations, not findings. The court has already signalled it's likely to grant Apple a preliminary injunction, and Apple's case goes to trial in July 2027.",
'{{ROBOT_1_FLAG}}': '📦 ROBOTICS · DELIVERY',
'{{ROBOT_1_HEADLINE}}': 'Yandex Plans to Test Humanoid Robots for Parcel Delivery Inside Buildings',
'{{ROBOT_1_SUMMARY}}': "Russian tech company Yandex reportedly plans a pilot in which humanoid robots deliver parcels by the end of 2026, Meduza reported on 27 November, citing sources quoted by the business paper Kommersant. In the first stage, Yandex's wheeled delivery rovers would bring orders to a building's entrance, and a humanoid would then carry them inside, where stairs, doors and lifts are hard for wheeled robots. Experts quoted by Kommersant called it more a pilot to test the technology than a commercial service, and Yandex hasn't publicly confirmed the details. Yandex already runs six-wheeled rovers delivering food in parts of Moscow. The idea of pairing a simple machine for the open ground with a humanoid for the awkward last few metres is one to watch for warehouses and job sites too.",
'{{ROBOT_1_URL}}': 'https://meduza.io/en/news/2026/11/27/russia-s-yandex-to-launch-delivery-using-humanoid-robots-kommersant-reports',
'{{AUS_1_HEADLINE}}': "Wild Weekend of Storms Caps Off Australia's Wettest El Niño Spring on Record",
'{{AUS_1_SUMMARY}}': "A wet and stormy weekend across much of the country is finishing off what the ABC reports will be Australia's wettest spring on record for an El Niño year. El Niño usually means drier conditions for eastern Australia, but this year frequent rain events over the past two months have kept soaking large parts of the country. Melbourne got its share yesterday, with storms and heavy rain on election day. Spring officially ends on Monday, and the Bureau of Meteorology's seasonal summary will confirm the final numbers. For outdoor trades, it's been a frustrating season of lost days, and the forecast heat later this week will be a welcome change for anyone trying to catch up.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-11-28/australia-wild-weekend-weather-caps-off-wettest-el-nino-spring/107435544',
'{{AUS_2_HEADLINE}}': 'Nathan Lyon Axed as Australia Names Its Test Squad for the New Zealand Series',
'{{AUS_2_SUMMARY}}': "Veteran off-spinner Nathan Lyon has been left out of Australia's Test squad for the home series against New Zealand, the ABC reported on Saturday. The first Test starts on 9 December. Lyon has been Australia's first-choice spinner for well over a decade and is one of the country's highest Test wicket-takers, so his omission is a big call by the selectors. It follows earlier decisions that also left Marnus Labuschagne out of contention for the series. Selectors haven't said whether it's the end of Lyon's Test career, and he could still return later in the summer. Expect plenty of talk about it on the radio this week.",
'{{VIC_1_HEADLINE}}': 'Coalition Wins Victoria in a Landslide, and Jess Wilson Will Be Premier',
'{{VIC_1_SUMMARY}}': "The Coalition has swept Labor out of office after 12 years, and Liberal leader Jess Wilson, 36, will become Victoria's 51st premier and its first woman elected to the job at the ballot box. Ben Carroll conceded in a phone call to Wilson before 8.30 pm and lost his own seat of Niddrie. Early counting had the Coalition's primary vote around 34%, One Nation about 23.5%, the Greens 15.9% and Labor just 15.6%, a historic collapse. The ABC had One Nation on track for five seats and possibly three more, and the Greens strong in inner Melbourne. In her victory speech, Wilson said Victorians had sent a clear message and pledged to cut crime, ease cost-of-living pressures and restore trust in government. Prime Minister Anthony Albanese has congratulated her. Counting continues, so final seat numbers may take days.",
'{{SCI_1_FLAG}}': '⚛️ PARTICLE PHYSICS · CERN',
'{{SCI_1_HEADLINE}}': 'CERN Experiment Sees Possible First Hint of Hidden Structure in the Vacuum',
'{{SCI_1_SUMMARY}}': "The ATLAS collaboration at CERN's Large Hadron Collider has reported more particle collisions with a particular pattern than expected, which could be the first sign of something called QCD instanton processes, Phys.org reported on 27 November. The Standard Model of particle physics predicts instantons, which are a kind of tunnelling event in the forces that bind quarks together and reflect a hidden structure in what physicists call the vacuum. They've never been directly observed. The result has been posted as a preprint on arXiv and hasn't yet been peer reviewed. The team describes it as a hint rather than a discovery, so it'll need more data and independent checks before anyone calls it confirmed.",
'{{INSIGHT_TITLE}}': 'New Government, New Rules: Use AI to Track the Policy Changes That Hit Your Business',
'{{INSIGHT_BODY}}': 'Victoria has a new government for the first time in 12 years, and over the next year that will mean changes to things that affect a trades business: state contracts and procurement, payroll tax, WorkSafe priorities, planning approvals and energy policy. Most small operators find out about these changes late, from a supplier or a client. Set up a simple habit instead. Once a fortnight, give an AI assistant the new government\'s announcements and media releases, or a few news articles, and ask: "What here could affect a small industrial coatings business in Melbourne\'s south-east, and what should I do about it?" Keep the answers in one running document, and check anything important against the official source before you act. When a change matters, such as a new tender panel or a tax threshold, put a date in the diary. It takes ten minutes, and it means you hear about new rules before they cost you, not after.',
'{{FACT_1}}': "Joan Kirner became Victoria's first female premier in 1990 without winning an election, after taking over from John Cain, and she lost the 1992 election to Jeff Kennett. That's why Jess Wilson is the first woman to win the job at the ballot box.",
'{{FACT_2}}': "When NASA's DART spacecraft slammed into the asteroid Dimorphos in September 2022, it shortened the moonlet's orbit around its larger partner Didymos by about 32 minutes, the first time humans have deliberately changed the motion of a celestial body.",
'{{FACT_3}}': 'The name "Black Friday" for the shopping day after US Thanksgiving is usually traced to Philadelphia police in the 1950s and \'60s, who used it to describe the traffic chaos as crowds of shoppers poured into the city.',
'{{JOKE_SETUP}}': "Why was the roofer so relaxed about Victoria's election result?",
'{{JOKE_PUNCHLINE}}': "He's always said the best jobs start with a change at the top.",
'{{CLOSING_QUOTE}}': '"Change is the law of life. And those who look only to the past or present are certain to miss the future."',
'{{CLOSING_ATTR}}': '— John F. Kennedy',
'{{CLOSING_MESSAGE}}': "It's Sunday, and Victoria woke up to a new government: Jess Wilson will be premier after a Coalition landslide ended 12 years of Labor rule. Whatever you think of the result, there'll be new policies coming, so it's worth keeping an eye on what changes for small business. The storms have moved through, and today should be a cool, showery one, good for catching up on the books or resting up. The Black Friday sales run until tomorrow if there's gear you've been holding off on, but don't let an AI agent loose on the credit card. Get ready for a big swing in the weather: it's mid-20s by Tuesday and around 34°C on Thursday, so plan outdoor jobs for the early mornings. Enjoy the rest of the weekend.",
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
