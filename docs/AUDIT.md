# BZ Chemical — Website Audit & Rebuild Kit

Source: https://www.bzchemical.com/v2/ (audited 29 Nov 2026)
Platform: Joomla! 1.5, template "JA Mesolite" (2008). Fixed 952px desktop layout, not mobile-friendly.

---

## 1. Global information

| Item | Value |
|---|---|
| Legal name | BZ CHEMICAL INDUSTRIES (M) SDN BHD |
| Short name | BZ Chemical |
| Address | No. 41A, Jalan SG3/12, Pusat Bandar Sri Gombak, 68100 Batu Caves, Selangor Darul Ehsan, Malaysia |
| Tel | +603 - 6188 8477 |
| Fax | +603 - 6184 1559 |
| Email | info@bzchemical.com |
| Founded | December 1996 |
| Footer copyright | Copyright © 2026 BZ Chemical. All Rights Reserved. Designed by designetworks.com (http://www.designetworks.com/) |

**Meta description:** BZ Chemical - Manufacturer and Distributor of Industrial, Maintenance and Hygiene Cleaning Chemical for institutional. i.e Offices, Factory, Hotel, Hospital, Clinic, Houses etc.

**Meta keywords:** Malaysia Industrial Cleaning Chemical Suppliers, bz chemical, cleaning chemicals, hygiene cleaning chemicals, industrial cleaning chemicals, Aromok, Strawbery Freshner, Rig Wash

**Current brand colours (from template CSS):** accent blue `#00A9DD`, dark nav/footer `#333333`, page background `#F0F0F0`, body text `#666666`, borders `#E6E6E6`, light panels `#F7F7F7`. Font: Arial / Tahoma.

---

## 2. Site map & how pages link

```
Home (/v2/)
├── About Us ............ id=83
├── Our Product ......... id=86  ── 16 category boxes ──┐
│                                                      ├── Degreaser (101)
│                                                      ├── Detergent (100)
│                                                      ├── Bleach (99)
│                                                      ├── Freshener (98)
│                                                      ├── Toilet Maintenance (97)
│                                                      ├── Hand Soap (96)
│                                                      ├── Body Care (95)
│                                                      ├── Glass Cleaner (94)
│                                                      ├── Floor Specialist (93)
│                                                      ├── Food Sanitizer (92)
│                                                      ├── Stripper (102)
│                                                      ├── Auto Dishwash (89)
│                                                      ├── Stainless Steel Cleaner (88)  ⚠ box links to 95
│                                                      ├── Car Care (87)
│                                                      ├── Disinfectant  ⚠ links to 103 (Oil & Gas)
│                                                      └── Oil & Gas (103)
├── Our Company ......... id=84
├── Our Business Partners id=85  (8 in-page anchors #1–#8)
├── Online Enquiry ...... enquiry form (com_qcontacts)
└── Contact Us .......... address + map (com_google)
```

### Main menu (left sidebar on every page — this is the real navigation)

| Label | URL |
|---|---|
| Home | https://www.bzchemical.com/v2/ |
| About Us | https://www.bzchemical.com/v2/index.php?option=com_content&view=article&id=83&Itemid=72 |
| Our Product | https://www.bzchemical.com/v2/index.php?option=com_content&view=article&id=86&Itemid=29 |
| Our Company | https://www.bzchemical.com/v2/index.php?option=com_content&view=article&id=84&Itemid=73 |
| Our Business Partners | https://www.bzchemical.com/v2/index.php?option=com_content&view=article&id=85&Itemid=74 |
| Online Enquiry | https://www.bzchemical.com/v2/index.php?option=com_qcontacts&view=contact&id=1&Itemid=75 |
| Contact Us | https://www.bzchemical.com/v2/index.php?option=com_google&view=google&id=1&Itemid=76 |

The top dark bar only contains one item: **Home** (…?option=com_content&view=frontpage&Itemid=77).

### Quick-link image buttons (shown on every page, above the menu)

| Image | Goes to |
|---|---|
| https://www.bzchemical.com/v2/images/pic10.jpg | Our Company |
| https://www.bzchemical.com/v2/images/pic8.jpg | Our Product |
| https://www.bzchemical.com/v2/images/pic9.jpg | Our Business Partners |
| https://www.bzchemical.com/v2/images/pic11.jpg | Online Enquiry |

### Sidebar contact box (every page)
Image https://www.bzchemical.com/images/stories/pic4.jpg, then Tel : +603 - 6188 8477 · Fax : +603 - 6184 1559 · E-Mail : info@bzchemical.com (mailto link)

### External links
- mailto:info@bzchemical.com
- http://www.designetworks.com/ (footer credit)

---

## 3. Asset inventory (images)

| Purpose | URL |
|---|---|
| **Header logo/banner** (750×126, CSS background) | https://www.bzchemical.com/v2/templates/ja_mesolite/images/logo.png |
| Footer sub-logo (150×70) | https://www.bzchemical.com/v2/templates/ja_mesolite/images/logo-sub.gif |
| Home slideshow image | https://www.bzchemical.com/v2/images/stories/slideshow2/img-0.jpg (folder may hold more: img-1.jpg, img-2.jpg… — directory is not publicly listable) |
| Quick-link: Our Company | https://www.bzchemical.com/v2/images/pic10.jpg |
| Quick-link: Our Product | https://www.bzchemical.com/v2/images/pic8.jpg |
| Quick-link: Business Partners | https://www.bzchemical.com/v2/images/pic9.jpg |
| Quick-link: Online Enquiry | https://www.bzchemical.com/v2/images/pic11.jpg |
| Sidebar contact image | https://www.bzchemical.com/images/stories/pic4.jpg |
| About Us banner | http://bzchemical.com/images/stories/pic_aboutUs.jpg |
| Our Company banner | https://www.bzchemical.com/v2/images/pic_company.jpg |
| Our Product banner (also on every category page) | https://www.bzchemical.com/images/stories/pic_product.jpg (and /v2/images/stories/pic_product.jpg) |
| Business Partners banner | https://www.bzchemical.com/images/stories/pic_business.jpg |
| Online Enquiry image | https://www.bzchemical.com/v2/images/stories/contact.jpg |
| Bullet dot | https://www.bzchemical.com/images/stories/pic_dot.jpg |
| Back-to-top icon | https://www.bzchemical.com/images/stories/backtotop.jpg |
| Rounded box corners (decorative — not needed in rebuild) | …/images/stories/box_top_left2.jpg, box_top_right2.jpg, box_bottom_left2.jpg, box_bottom_right2.jpg |
| Template bits (not needed) | …/templates/ja_mesolite/images/bg.png, arrow.png, bullet.gif, main-tl.gif, main-tr.gif, main-bl.gif, main-br.gif |

Note: there are **no product photos** anywhere on the site — products are text only.

---

## 4. Page content (verbatim)

### 4.1 Home
- Slideshow: img-0.jpg
- Heading: **BZ Chemical**

> **BZ CHEMICAL INDUSTRIES** is a nationwide chemical manufacturer that specializes in cleaning chemical products and system specifically designed for hard surface cleaning in various industries. For the past ten years, we have been continuing investing our profit into research and developments. The outcome of this research enable us to develop our Customized Chemical Program, which give us the unique ability to custom blend chemicals to meet our customers requirement that has increased the product performance and productivity.
>
> This innovative technology has fuelled our growth which resulted, we are now one of the fastest growing industrial cleaning chemicals in the region. BZ CHEMICAL INDUSTRIES is recognized among food processing, oil & gas exploration and building maintenance industries, by having value added premium products and systems. We attribute much our success to the value we provide to our customers in the form of product performance and services.

### 4.2 About Us
Banner: pic_aboutUs.jpg

**MISSION** — To be the best and innovative manufacturer and supplier of industrial, maintenance and hygiene cleaning chemicals which products meet high international standard. The consistent high quality comes together with good manufacturing practice and environmental friendly raw material.

**VISION** — Bz Chemical Industries team is recognized as a respected and reliable supplier of industrial cleaning chemical products through:
- Commitment and dedication to our stated values and mission
- Highly motivated and competent people
- Increasing our turnover,production,quality and deliveries whilst maintain our standards of excellence **IN A WINNING ENVIRONMENT**

**QUALITY** — Internationally formulated and complied with British Standard based on hygienic practice and safe for food processing. The raw materials are imported from reputable international suppliers suich as KOA Chemical, Hunstman Corporation, BASF Chemical, AKZO NOBEL, and RHODIA etc

**TYPE OF BUSINESS** — Manufacturer and Distributor of Industrial, Maintenance and Hygiene Cleaning Chemical for Industrial, institutional. i.e Oil & Gas exploration ,Food Factory, Hotel, Hospital, Clinic, etc.

### 4.3 Our Company
Banner: pic_company.jpg

> **Bz Chemical** Industries was founded in December 1996 by a group of Malaysian entrepreneurs with a common vision to establish Malaysian multinational conglomerate in the manufacturing of industrial, maintenance and hygiene cleaning chemicals.
>
> It takes time to develop & grow a business properly and that is what we have been doing for all of these years. More than 12 years of experience and success confirms our philosophy that only way we can earn and retain a customer's patronage is by continuing to deliver objective value for money in terms of reliable high quality products and services.
>
> In 1996, Bz Chemical Industries began as a small company specializing in transportation and trading cleaning chemicals. In 1998 we branched out by manufacturing our products through our expertise by using technologies from U.K and research and development. With construction of a new manufacturing facility in May 2001, since then it allowed us to rapidly move into industrial hard surface water based cleaning chemicals. Through our research and development effort we have been able to develop superior products and services. With combined workforces to continuously provide world-class products and services at the competitive cost for optimum results.

Timeline extractable for design: 1996 founded (trading) → 1998 own manufacturing (UK technology) → May 2001 new manufacturing facility.

### 4.4 Our Business Partners
Banner: pic_business.jpg · Intro: **Please select from the categories below for more details :**

1. **Food Factories / Manufacturer** — We has been supplies to various food grade chemicals to food & beverage processing plant such as breweries dairy plant, soft drink manufacturer, meat processing and many others. Our high quality products and equipment complement each others to reduce wastage and energy save to give optimum results. We also supply our products in rail transport cleaning & maintenance, general engineering workshop, aviation general cleaning company throughout our country.
2. **Petrol Station Operator** — We have been supplies our products to petrol station operator such as Petronas, Shell, Mobil/Esso, and BHP throughout the country to do the cleaning at their heavy traffic buildings. We are constantly supply more than 300 station till now.
3. **Janitor and Cleaning Services Provider** — Our products was well known by janitor and cleaning services company due to finish quality and final cost effectiveness. This is due to demanding a high level of cleanliness and hygiene standard by most of their customers.
4. **Commercial Building & Maintenance** (menu label: Commercial Building & Maintenance Operator) — Our products also has been specified by most of high rise building, hospital, office, municipal/state government contract customers because of problem solved and technical expertise provided. Our products able to solve such as external cleaning, grease accumulation, control odour, disinfectant and wastewaters treatment plants.
5. **Food Chains and Restaurants** — With our products quality and effectiveness we are able to solve food chains & restaurants kitchen through hygienic process and good dispensing system.
6. **Hotel, Resort and Gold Club Operator** — We are offer very competitive packages to this customer through our products, training and sales after services by our technical expertise. We covered from kitchen, housekeeping washroom and laundry chemical with our finest quality products compare with our competitor.
7. **Canopy and Signboard Cleaning Company** — We also supply safe chemicals to clean the canopy and signboard without damaging or faded the printing material surfaces.
8. **Oil and Gas Exploration Co / Rig wash** — We also supply the proven chemical to oil & gas company to do the cleaning, maintenance and rig wash chemicals. This is safe product and biogradable materials to environment.

Ends with "back to top" link.

### 4.5 Online Enquiry
Intro: We are here to help and we aim to resolve any problem. Please fill in the email form below and one of our Customer Care team will get back to you as soon as possible.
Image: contact.jpg

Form fields (in order):
1. Enter your Name (text)
2. E-mail address (email)
3. Contact No (hp/Office) (text)
4. Checkboxes: Request Catalogue · Request Quotation · Specification
5. Message Subject (text)
6. Enter your Message (textarea)
7. Checkbox: E-mail a copy of this message to your own address
8. Submit button (sends email to info@bzchemical.com via the Joomla contact component)

### 4.6 Contact Us
**BZ CHEMICAL INDUSTRIES (M) SDN BHD**
No. 41A, Jalan SG3/12, Pusat Bandar Sri Gombak, 68100 Batu Caves, Selangor Darul Ehsan. Malaysia.
Phone : +603 - 6188 8477 · Fax : +603 - 6184 1559 · E-mail : info@bzchemical.com
Right column: Google Map widget (old component — likely blank/broken; replace with a Google Maps embed of the address).

---

## 5. Products (verbatim) — 15 categories, 62 products

Our Product page intro: **Click The Categories Below to see details.**
Inside every category page there is a 3-column category menu with the same categories (the last item is labelled "Others", which opens Oil & Gas).

### Degreaser
Jump links: Aromok | Grease Buster | Solvent Degreaser | Safety Solvent | Cleaver

- **AROMOK** — AROMOK is a specialist cleaner and degreaser which readily emulsifies oil, protein, vegertable and general grime. AROMOK is effective for a wide variety of cleaning operation including floors and wall as well as most processing equipment, production floor. Due to its non-tainting bactericidal properties it is particularly suitable for hygiene operation.

  | Feature | Benefit |
  |---|---|
  | Bactericidal | AROMOK contains is a quaternary ammonium biocide which is active againts a broad spectrum of bacteria |
  | Biodegradable | AROMOK is fully biodegradable in both hard and soft water areas |
  | Economical | AROMOK can be diluted with up 30 parts of water |
  | Effective | AROMOK is specifically formulated to dissolve grease and grime without the need for hard scrubbing |
  | Unperfumed | AROMOK leaves no taint or smell on surfaces |
  | Safe | AROMOK is non-flammable and solvent free |

- **GREASE BUSTER** — Grease Buster is a specialized degreaser which rapidly removes industrial grease, animal fats, blood, protein and waste. Ideally for food industry. Grease Buster is effective for a wide variety of cleaning operation, that including floors and walls as most food procesing equipment, containers, work tables, production floor, drains and waste disposal units, leaving the surfaces bacteria free.
- **SOLVENT DEGREASER** — Solvent Degreaser is a concentrate emulsifiable solvent degreaser, designed to cut quickly though grease and grime. Use undiluted or dilute with paraffin or white spirit resulting in extremely low in-use cost.
- **SAFETY SOLVENT** — A fully inhibited chlorinated hydrocarbon solvent formulated to clean electrical equipment and to remove oil, dirt and grime from general machinery and equipment. Cab be applied by spray, cloth or by using dip tank and also suitable for use in vapor phase degreasing. It is non-flammable and highly non-conductive.
- **CLEAVER (CONCENTRATED DEGREASER)** — A highly concentrated solvent free cleaner and degreaser containing a blend of non caustic alkaline and versatile surface active agents, to remove grease, oil and other types of stubborn grime from a variety of surfaces. Powerful degreaser for mineral oil and lift dirt.

### Detergent
Jump links: Super Kleen | Noni | Silver Shine | Alkaline Cleaner | BZ Destainer | BZ Anti Foam | BZ Cream Cleaner | BZ Power Cut | Multi Purpose Strawberry | Powder Detergent

- **SUPER KLEEN** — Super Kleen is a combination of powerful blend detergents with high levels of skin conditioning agent which make it ideally for general hard surface cleaning as well as dish washing

  | Feature | Benefit |
  |---|---|
  | Biodegradable | Super Kleen is fully biodegradable in both hardand soft water areas. |
  | Economical | Super Kleen is concentrated and can be diluted with water |
  | Effective | Super Kleen is specially formulated to dissolve, grease and grime without the need for hard scrubbing. |
  | Skin Conditioner | Super Kleen leaves hand soft |
  | Perfume | Super Kleen contains a pleas citrus aroma |
  | Steak - Free Rinsing | Super Kleen leaves dishes steak free, therefore no need to use unhygienic towels |

- **NONI** — Noni is combination of powerful blend detergents with high level of skin conditioning agent which make it ideally for multi purpose cleaning as well as dish washing.
- **SILVER SHINE** — Silver Shine is latest formulation to shine the surfaces of material origin from SILVER and BRASS. This is a safe and fast method by soaking the parts in few minutes into concentrate. After few minutes, take out and rinse with plenty of water and wipe with clean cloth. The parts will shine and sparkling as original. SILVER SHINE is also can be used for hard stain or water scale removing into floor or toilet bowl when acid based detergent required. Please dilute with water accordingly before use.
- **ALKALINE CLEANER** — Alkaline Cleaner is a blend of caustic alkalis and special surface active agent which combine to provide a powerful, viscous liquid cleaner. Alkaline Cleaner clings to the surface dissolving and decarbonising deposits of fats, grease and oil from ovens, cooking utensils, deep fat friers and other kitchen equipment. It can also be used for air-condition coil cleaning jobs.
- **BZ DESTAINER** — Crockery and Utensil Distaining Powder. A soluble free flowing detergent powder developed for the quick and safe removal of stains from urns, teapots and cup made of stainless steel, plated ware, chinaware and plastic ( including melamine ). For catering and food processing industry.
- **BZ POWERCUT** — Powercut is a caustic based, degreasing powder concentrate, which is effective for the heaviest cleaning and degreasing operations. Due to high concentration of sequestrates present in Powercut, it can be used in both hard and soft water areas.
- **BZ CREAM CLEANER** — A powerful cream cleanser with mild abrasive media, suitable for removing even stubborn stains from most hard surfaces, including baths, sinks, cookers, stainless steel sinks and fitments, tiled areas and paintwork surfaces. Suitable for external highrise building cleaning with coated alucarbon material without scratches.
- **MULTI PURPOSE STRAWBERRY** — Multipurpose Strawberry is a powerful detergent suitable for contract cleaning company which makes it ideally for multipurpose floor cleaning as well as dish washing.
- **BZ POWDER DETERGENT** — Multi purpose powder detergent for floor cleaner or laundry purpose.
- *(BZ Anti Foam — listed in jump links but no description exists)*

### Bleach
- **SODIUM HYPOCHLORITE** — A powerful 10% hypochlorite disinfectant which kills all known germs and destroys unpleasant odors by oxidation. Secure concentrated bleach can be used for general disinfection of drains, toilets, sinks and waste bins.
- **BZ SANIKLOR** — General purpose bactericidal detergant powder. Consists of mild alkaline, surfactants and orgenochlorine bactericides. It has been specially developed to remove grease, body fats and general soiling from tiles and most other surfaces. BZ SANIKLOR doesn't not foam and therefore can be used to clean the surrounds of swimming pools and leisure pool areas.
- **BZ KLOROK** — A powerful hypochlorite detergent which kills all known germs and to remove stain from white fabric and can be use for general disinfection of drains, toilets, sinks and waste bins
- **SWIMMING POOL CHLORINE** — 70% active chlorine for pool water treatment

### Freshener
- **STRAWBERRY FRESHENER** — Strawberry Freshener clean disinfects and deodorized all washable surfaces in one labour saving operation. It will remove unpleasant dour with neutral strawberry perfume. Strawberry Freshener is fully biogredable, containing no caustic, acid or harmful solvent. It is contain a quaternary ammonium biocide for broad spectrum of bactericidal kill.

  | Feature | Benefit |
  |---|---|
  | Biodegradable | Strawberry Freshener is fully biodegradable. |
  | Economical | Strawberry Freshener is concentrated and can be diluted with water. |
  | Effective | Strawberry Freshener is formulated to clean, disinfectant and deodorized floor without rinsing (3 in 1). |
  | Perfume | Strawberry Freshener is using neutral fine aroma and lasting(proven) |

- **LEMON FRESHENER** — Lemon Freshener clean, disinfects and deodorized all washable surface in one labour saving operation. It will removing unpleasant odour with neutral lemon perfume. Lemon perfumed is fully biodegradable, containing no caustic acid or harmful solvent. It is contain a quaternary ammonium biocide for broad spectrum of bactericidal kill.
- **LAVENDER FRESHENER** — (same text as Lemon, with "lavender")
- **APPLE FRESHENER** — (same text as Lemon, with "apple")
- **FLORAL DREAM FRESHENER** — Floral Dream Freshener clean, disinfects and deodorized all washable surfaces in one labor saving operation. It wills removing unpleasant odour with neutral floral dream perfume. Floral Dream Freshener is fully biodegradable, containing no caustic, acid or harmful solvent. It is contain a quaternary ammonium biocide for broad spectrum of bactericidal kill.
- **ORANGE FRESHENER** — Orange Freshener clean, disinfects and deodorized all washable surfaces in one labor saving operation. It wills removing unpleasant odour with neutral floral dream perfume. Orange Freshener is fully biodegradable, containing no caustic, acid or harmful solvent. It is contain a quaternary ammonium biocide for broad spectrum of bactericidal kill.

### Toilet Maintenance
- **PINE CLEANER** — Pine Cleaner is a highly concentrated bactericidal cleaner widely used in hospital, school and public toilet for clean the floors, wall and other hard surface. A blend or surfactants combined with pure of pine oil to clean and disinfect of all washable surfaces, economically and effeciently in one operation.
- **TOILET BOWL CLEANER** — Combines highly active in organic acid with wetting agents, resulting in a Toilet Cleaner which actively discales, disinfect and deodorizes in one simple operation. Its clings to surface removing scale and algae, and with and anti microbal value of 50, its eradicates odor producing bacteria to leave ceramic toilet and urinal sparkling clean
- **SPEEDEE ACT** — A blend of organic acids and wetting agents, specifically formulated to descale, disinfect and deodorize toilets and urinals, buit is also widely used to clean swimming pool areas.
- **DEODORANT BLOCK** — A urinal block is made off 100% pure paradichlorobenzene plus with lemon or strawberry fragrance.Toss in urinal,trash receptacle or whenever deodorizing is needed.Urinal Block performance is not affected by water.

### Hand Soap
- **HEAVY DUTY HAND SOAP** — heavy Duty Hand Soap remove grease and grime from the most heavily soiled hands. Selected soap are blended with Lanolin and Glycerin to remove soiling without drying skin. Heavy Duty Hand Soap contain Lyptomene with aids the healing cuts and abrasions enabling skin rejuvenation.
- **BZ INDUSTRIAL HAND CLEANER** (jump link says "BZ Waterless Hand Gel") — Contain a lend of surface active agents, soap, emulsifiers, water softeners and skin conditioners combined with mild synthetic scrubbing agents. It is a safe, fact-acting heavy duty hand cleansing gel, specifically formulated to remove even ingrained heavy soiling at the same time re-moisturizing the skin to leave hands supple
- **LUXURY HAND SOAP** — Luxury Hand Soap with its combination of pearlised lotion soaps is ideally suited for use in all washroom for hand and body washing. Contains Lyptomene which aids to healing of cuts and abrasions.
- **BZ HAND SOAP** — Bz Hand Soap with its combination of lotion soap is ideally suited for use in all washrooms for hand and body washing. Contains Lyptomene which aids to healing of cuts and abrasions.
- **BZ BARRIER CREAM WITH LANOLIN** — Blend lanolin and emollients with water resistant oils to provide a protective layer againts solvents and many soils found in industry. In addition to being excellent general purpose barrier cream, it also an ideal after wash conditioning re-moisturizer, leaving skin supple
- **BZ BIOCIDAL HAND SOAP** — Bz Biocidal Handsoap is a sophisticated blend of mild soaps and a powerful food safe biocide. Bz Biocidal Handsoap is not perfumed and is non-tainting, ideally suitable for the hospital, catering and food processing industries.

  | Feature | Benefit |
  |---|---|
  | Bactericidal | Bz Biocidal Hand Soap is a completely effective Bactericidal cleaner which protects the skin from re-infection between washes. |
  | Economical | Bz Biocidal Hand Soap can be used sparingly, only a small amount is required to clean the hands |
  | Effective | Bz Biocidal Hand Soap creates a cream lather even in the hardest water |
  | Biodegradable | Bz Biocidal Hand Soap is fully biodegradable in both hard and soft water areas. |
  | Non-tainting | Bz Biocidal Hand Soap is non-perfumed and contains an FDA approved biocide making it ideal for use in hospital and food processing areas |
  | Approved | Bz Biocidal Hand Soap is fully approved by the Royal Institute of Public Health and Hygiene |

### Body Care
- **BZ HAND & BODY SHAMPOO** — Bz Hand & Body Shampoo blends effective mild soaps and pearlising agents with a fresh rose fragrance. BZ Hand & Body Shampoo removes everyday dirt and grime, leaving skin clean, soft and lightly perfumed.

### Glass Cleaner
- **GLASS CLEANER** — A special blend of surfactants and grease remover to clean and polish glass surfaces and mirror leaving a sparking streak free finish
- **SUPER GLASS CLEANER** — A super concentrated,heavy duty glass cleaner for use on windows,mirrors etc.Super Glass Cleaner does superb job of quickly removing road film.oily soil,dirt from all hard surfaces,but will absolutely not spot,streak or leave a hazy film.

### Floor Specialist
- **MOSAIC CLEANER** — A blend of inorganic acids and special surface active agent, coupled with a unique acid inhibitor. It is an extremely effective cleaner for the removal of cements, mortar strains, lime scale deposits, efflorescence and for the derusting of steel surface.
- **CARPET EXTRACTION SHAMPOO** — Blend control foaming detergent with brightening agent to leave carpet thoroughly clean and spot free when used thru a soil extraction machine.
- **BIOTEK PINE** — A multi purpose products formulated to clean and disinfect floors, wall and other hard surface effeciently while at the same removing unpleasant odors with pine fragance.
- **BIOTEK CITRUS** — A multi purpose products formulated to clean and disinfect floors, wall and other hard surface effeciently while at the same removing unpleasant odors with citrus fragance.
- **BIOTEK ODOURLESS** — A multi purpose formulated to clean and disinfects floor, wall and other hard surface effeciently while at the same time removing upleasant odors.
- **BIOTEK HARD SURFACE CLEANER** — A heavy duty product which combines powerful detergent with emulsifiers for removal of fresh and ingrained grime for many hard surfaces efficiently
- **BZ FLOOR POLISH** — A high solid metal-interlocked emulsion floor polish formulated to give a high degree of gloss, leveling and good black heel mark resistance.
- **BZ FLOOR SEAL** — Combines acrylic and urethane polymers with waxes and dispersing agents to provide a tough durable water based seal for many surfaces.
- **BZ POXY SEAL** — A single park clears thermoplastic acrylic copolymer solution for the coating of various substrates indoor or outdoor. BZ POXY SEAL will effectively coating many surface including wood, metal or brick wall for cement floor and concrete roof tiles.

  | Advantage | Detail |
  |---|---|
  | Water Proof | It prevent moisture penetration throw your floors. Thus warehouse that coated BZ POXY SEAL with has lower moisture and it prevent your goods from rust and spoilt |
  | Easy Cleaning | Floorings that coated with BZ POXY SEAL are found very easily clean |
  | Good Adhension | BZ POXY SEAL not only able to coat on cement floors, it also suitable for metal, wood and painted surfaces |
  | Weather Resistant | Surfaces coated with area able to stand sunlight without yellowing. Very hard it protects the floorings from being damaged. Anti-dust it made the daily cleaning and sweeping easier |
  | Anti Tyre being Used | It prevent any tyre marks left on the floor especially when forklift are being used |

- **BZ BUFFING SOLUTION** — Spray buff emulsion combine cleaner and polish for maintaining polished floors giving an improved overall cleaning standard with a durable and hard wearing surface. The detergent additive in BZ Buffing Solution provides good wear resistant film with low dirt absorption and good water repellency.

### Food Sanitizer
- **HEAVY DUTY SANITIZER** — Heavy Duty Sanitizer is concentrate sanitizer for the food industry. A blend of high activity detergent, water softening agents and powerful quaternary ammonium biocides to provide effective one or two stage cleaning disinfections. Its can be diluted up to 180 parts of either hard or soft water depend upon degree of soiling. very low intoxicity containing no perfume and non tainting provide effective action against gram +ve bacteria as well fungi and yeast.
- **BZ SANIKLOR** — (same as under Bleach)
- **BZ HAND SANITIZER** — A refeshing alcohol-based hand saniziter that kill 99% of most common illness germ in alittle as 15 second without water. Bz Hand Sanitizer used on hand without soap, water or towel, leaving them feeling refreshed and soft. Bz Hand Sanitizer is instant hand sanitizer formulated for used by employees in the food and beverage production and processing industries, where contaminated hand is great risk to safe food handling. It is applied for all employees whose hands are constantly control harmful pathogens usually transmitted by the hand. Studies shown the good hygiene practice is important for maintaining lifestyle. In fact over 80% of all infection illness are spread by the hand. When you can't get soap and water, instant Hand Sanitizer is a convenience effectively way to kill germs than may causes illness that are transmitted by hand. Use Bz Hand Sanitizer anytime at any place

### Stripper
- **BZ QUICK STRIPPER** — An Emulsion polish stripper with blend alkalis, solvents and penetrating agents formulated to removes floor polish without machine scrubbing. Can avoid the need for rinsing when spray stripping

### Auto Dishwash
- **BZ AUTO DISHWASH** — A concentrate detergent dispensed through the BZ dosing system for use in machine dishwashers, Bz Autodish Wash will leave dishes and cutlery clean and sparkling
- **BZ RINSEAID** — Bz Rinseaid is a blend of low foaming non-ionic detergents and alcohols which ensure excellent wetting and draining properties. Bz Rinseaid is injected into the final rinse water through the BZ Chemical dosing system to speed up drying of crockery and leave a sparkling smear-free finish. Bz Rinseaid also act as a foam dispersant in the machine wash tank
- **BRAVO** — A concentrated chlorinated detergent dispensed through the BZ Chemical dosing system for use in machine dishwashers, BRAVO will leave dishes and cutlery clean, sparkling and kill all germ to give hygiene result.

### Stainless Steel Cleaner
- **BZ STAINLESS STEEL CLEANER & POLISH** — An emulsion cleaner and polish-maintainer that cleans, protects and give a brightened and shiny appearance. Remove stubborn stain and greasy mark from stainless steel and other bright metal surfaces. After cleaning, surfaces can be buffed to be left shining and germ free.
- **TWINKLE TINO** — This is a non-fuming mineral acid combined with selected surfactants and inhibitors which effectively clean all stainless steel surfaces and brighten it. It also de-rusts and descales metal to leave a passivated surface ready for further protective coating treatment if required.

### Car Care
- **SNOW CAR SHAMPOO** — Snow Car Shampoo is a concentrated blend of neutral detergents, formulated to remove the heaviest grease and grime from both new and used vehicles without affecting the paintwork
- **ENGINE CLEANER** — A concentrated blend of detergents and sequestering agents combined to effectively remove traffic film, oils and grease from all kinds of engine vehicles and most hard surfaces. Does not contain any caustic alkalis and is formulated to be used with safety on most painted surfaces.
- **POLISH TYRE** — A silicon formulated which restores vehicle tyre to a new showroom finish

### Oil & Gas
- **RIGWASH** — Rigwash 5415 and Rigwsah 5569 is biodegradable waterbase concentrated for oil & Gas rigwash/deckwash
- **BZ OIL SPILLS DISPERSANT (OSD)** — Reliable oils spill dispersant

### Disinfectant
- Shown as a category box but **has no page of its own** (link opens Oil & Gas).

---

## 6. Problems found on the current site

**Broken / wrong links**
1. "Stainless Steel Cleaner" box on Our Product links to article 95 → opens **Body Care**, not Stainless Steel.
2. "Disinfectant" box links to article 103 → opens **Oil & Gas**. No Disinfectant content exists.
3. Two empty category boxes at the end of the Our Product grid.
4. Hidden empty links on category pages pointing to old article IDs 12, 13, 14, 17 and an anchor `#autodishwashing` that doesn't exist.
5. In-page jump links that don't match: Detergent "BZ Anti Foam" (no content), Power Cut and Multi Purpose Strawberry both go to #8; Freshener Apple and Orange both go to #4, Floral Dream missing from jump list; Hand Soap "BZ Waterless Hand Gel" label vs "BZ Industrial Hand Cleaner" content; Car Care "Car Shampoo" vs "Snow Car Shampoo".
6. Category menu calls the last item "Others" on most pages but "Oil & Gas" on the Oil & Gas page.

**Structure / UX**
7. Top bar has only "Home"; the real menu is buried in the left sidebar.
8. Breadcrumb on product pages shows only "Home" (no category).
9. Browser tab titles on product pages are lowercase slugs ("degreaser", "shampoo").
10. No product photos; products are long text walls.
11. Contact Us map is an old Joomla component and likely shows nothing.
12. Fixed-width 952px layout, not responsive, no mobile menu.
13. Images loaded from mixed paths (`/images/` vs `/v2/images/`, some over plain `http://`).
14. Joomla 1.5 is from 2008 and unsupported — a security risk; the rebuild should move off it.

**Content (keep as-is unless the client approves fixes)**
15. Stale time claims: "past ten years" and "more than 12 years" (company is ~30 years old).
16. Typos: suich, Hunstman (Huntsman), Gold Club (Golf Club), biogradable, vegertable, againts, Cab be, Steak-free (streak-free), dour, Distaining, Rigwsah, Adhension, single park (single pack), "doesn't not foam", etc.
17. Orange Freshener text says "floral dream perfume" (copy-paste error).
