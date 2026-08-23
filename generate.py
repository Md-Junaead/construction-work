import json

# ---------- Data: 50 CONSTRUCTION-ONLY businesses across Boston-area towns ----------
towns = ["Boston","Cambridge","Somerville","Quincy","Newton","Brookline","Medford","Malden",
         "Waltham","Everett","Revere","Chelsea","Braintree","Dedham","Watertown","Arlington",
         "Lynn","Peabody","Salem","Framingham","Woburn","Melrose","Stoneham","Natick","Needham"]

# All within Construction — (sub-niche, business-suffix, service1, service2, service3, headline, sub)
niches = [
 ("General Contractor","Construction Co.","Remodeling","New Builds","Commercial","Built to last.","Licensed, insured, on-site every day."),
 ("Roofing Company","Roofing Co.","Roof Repair","Full Replacement","Storm Damage","Over your head, done right.","Free inspections, same-week estimates."),
 ("Home Remodeling","Remodeling Co.","Kitchens","Bathrooms","Basements","Renovated, not just redone.","Design-to-build under one roof."),
 ("Deck & Patio Builder","Deck Builders","Custom Decks","Patios","Pergolas","Outdoor space, built right.","Free 3D design with every quote."),
 ("Kitchen & Bath Remodeling","Kitchen & Bath","Kitchen Remodel","Bath Remodel","Custom Cabinetry","Rebuilt around how you live.","In-house designers, no subcontractor guesswork."),
 ("Home Additions","Additions Co.","Room Additions","Second Story","In-Law Suites","More space, same address.","Full permitting and design handled for you."),
 ("Masonry Contractor","Masonry Co.","Brickwork","Stone Patios","Chimney Repair","Built stone by stone.","Three generations of masonry craft."),
 ("Siding Contractor","Siding Co.","Vinyl Siding","Fiber Cement","Trim & Fascia","Weatherproof, and it shows.","Free estimates, most jobs done in days."),
 ("Concrete Contractor","Concrete Co.","Driveways","Foundations","Walkways","Poured to last decades.","Licensed crews, no subcontracted labor."),
 ("Framing Contractor","Framing Co.","Residential Framing","Commercial Framing","Timber Frame","The bones of it, done right.","Precision framing crews, on schedule every time."),
 ("Demolition Contractor","Demolition Co.","Interior Demo","Full Demolition","Debris Removal","Cleared, safely and fast.","Fully licensed and insured demo crews."),
 ("Excavation Contractor","Excavation Co.","Site Prep","Grading","Utility Trenching","Ground work, done properly.","Modern equipment, experienced operators."),
 ("Foundation Repair","Foundation Repair","Crack Repair","Underpinning","Waterproofing","Fixed from the ground up.","Free foundation inspection with every visit."),
 ("Custom Home Builder","Custom Homes","New Construction","Design-Build","Luxury Homes","Your home, built from scratch.","In-house architects and project managers."),
 ("Basement Finishing","Basement Finishing","Full Finishing","Wet Bars","Home Theaters","Unused space, finally used.","Free design consultation, fixed-price quotes."),
 ("Garage Builder","Garage Builders","Detached Garages","Attached Garages","Workshop Spaces","A garage built to work in.","Custom sizes, most builds done in 3 weeks."),
 ("Fence Installation","Fence Co.","Wood Fencing","Vinyl Fencing","Chain Link","Property lines, marked properly.","Same-week installs, all materials guaranteed."),
 ("Flooring Installation","Flooring Co.","Hardwood","Tile","Luxury Vinyl","Floors that hold up.","Free samples, most rooms done in a day."),
 ("Drywall Contractor","Drywall Co.","Hanging & Finishing","Repairs","Texture Matching","Smooth walls, no shortcuts.","Dust-contained work, clean job sites."),
 ("Insulation Contractor","Insulation Co.","Spray Foam","Attic Insulation","Air Sealing","Sealed tight, priced fair.","Free energy audit with every estimate."),
 ("Window & Door Installation","Windows & Doors","Window Replacement","Entry Doors","Patio Doors","Sealed, styled, and quiet.","Lifetime warranty on all installs."),
 ("Exterior Painting Contractor","Painting Co.","Exterior Painting","Deck Staining","Power Washing","Color that holds up outside.","Free color consultation, 2-year warranty."),
 ("Waterproofing Contractor","Waterproofing Co.","Basement Waterproofing","Sump Pumps","French Drains","Dry basements, guaranteed.","Lifetime transferable warranty included."),
 ("Handyman & Renovation Services","Handyman Services","Repairs","Small Renovations","Punch Lists","Small jobs, done properly.","No job too small, licensed and insured."),
 ("Property Renovation Company","Renovation Group","Full Renovations","Flip Projects","Historic Restoration","Restored with the original in mind.","Project managers on-site through every phase."),
]

accents = ["#FF6B1A","#5B4FE8","#0E9F6E","#E8455B","#0EA5C4","#C9781E","#8E4FE8","#2C7A4B",
           "#D6455B","#1F7A8C","#E86A1A","#4F5FE8"]

projects = []
town_i = 0
for round_num in range(2):  # each sub-niche appears twice, in different towns -> 50 total
    for i, (niche, suffix, s1, s2, s3, headline, sub) in enumerate(niches):
        town = towns[town_i % len(towns)]
        town_i += 1
        name = f"{town} {suffix}"
        slug = name.lower().replace(" ", "-").replace("&","and").replace(".","").replace("'","")
        slug = "-".join([p for p in slug.split("-") if p])
        idx = len(projects)
        accent = accents[idx % len(accents)]
        projects.append({
            "id": idx+1, "slug": slug, "name": name, "niche": niche, "town": town,
            "s1": s1, "s2": s2, "s3": s3,
            "headline": headline, "sub": sub, "accent": accent,
            "years": 8 + (idx*3) % 22, "projectsdone": 60 + (idx*17) % 400
        })

with open("projects.json","w") as f:
    json.dump(projects, f, indent=2)

print(f"generated {len(projects)} construction-only projects")
