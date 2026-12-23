"""One name for each road spot, made by hand from the checkers' place names, before any total was seen.

Two names are one spot when they are one junction, underpass or flyover with the roads under and beside it, or two
points on one road within about 500 m. When unsure they are one. Names not listed stand for themselves.

Changed after the count was frozen: four names that lie more than 500 m from the rest of their group, and are plainly
other junctions, now stand alone (Mysore Bank Circle, Subbaiah Circle, Hennur flyover, Geddalahalli). None was joined.
"""

SAME = {
    "Hosur Road at Veerasandra": ["Hosur Road at Veerasandra signal"],
    "Hosur Road at Hennagara Gate": ["Hosur Road at Kittaganahalli Cross, Chandapura"],
    "Bannerghatta Road at Hulimavu metro station": ["Bannerghatta Road at Shahi Exports, Hulimavu"],
    "Dommasandra Circle": ["Dommasandra Circle, Sarjapur Road"],
    "Sarjapur Road at RGA Tech Park": ["Sarjapur Road at RGA Tech Park (Carmelaram)"],
    "Hosur Road at Garvebhavipalya": [
        "Electronic City flyover at Garvebhavipalya", "Hosur Road at Hongasandra metro station"],
    "Hosur Road at Rupena Agrahara": [
        "Hosur Road at Roopena Agrahara", "Hosur Road, Silk Board to Roopena Agrahara",
        "Hosur Road, Silk Board to Rupena Agrahara"],
    "Silk Board junction": ["Outer Ring Road, BTM 29th Main to Silk Board"],
    "Jayadeva underpass": ["Jayadeva underpass, Bannerghatta Road"],
    "Iblur junction": ["Ibblur junction"],
    "Madiwala underpass (Ayyappa temple)": [
        "Madiwala (Ayyappa temple) underpass", "Madiwala Ayyappa underpass"],
    "Outer Ring Road at Ecospace": [
        "Outer Ring Road at Ecoworld (next to Ecospace)", "Outer Ring Road at Ecoworld"],
    "Sakra Hospital Road": ["Devarabeesanahalli road at Sakra Hospital", "Bellandur Kodi at Sakra Hospital"],
    "Kadubeesanahalli underpass": [
        "Kadubeesanahalli underpass, Outer Ring Road", "Outer Ring Road at Kadubeesanahalli"],
    "Srinivagilu junction": [
        "Srinivagilu junction, Intermediate Ring Road", "Srinivagilu junction, Inner Ring Road", "Ejipura junction"],
    "Balagere Road at Ekya school": ["Panathur Main Road at Sekhar Bellevue"],
    "Ashoka Pillar, Jayanagar": ["Ashoka Pillar circle, Jayanagar"],
    "Nayandahalli junction": ["Nayandahalli flyover", "Nayandahalli underpass"],
    "Mysuru Road at Gali Anjaneya temple": [
        "Gali Anjaneya temple, Mysuru Road", "Mysuru Road at Satellite bus terminal"],
    "Domlur flyover": ["Intermediate Ring Road, Embassy Golf Links to Domlur flyover"],
    "Mysuru Road at KR Market": [
        "Mysuru Road below BGS flyover at KR Market", "KR Market flyover ramp", "Avenue Road at KR Market"],
    "Yemalur Main Road": ["Yemalur junction, Old Airport Road"],
    "Town Hall and Corporation Circle": [
        "Town Hall junction", "Corporation Circle (Hudson Circle)", "Corporation Circle"],
    "SJP Road": ["SJP Road, City Market Circle to SJP Circle"],
    "Chickpet metro station": ["Chickpet metro station frontage", "Chickpet metro station road"],
    "Sultanpet Main Road": ["Sultanpet junction"],
    "Binny Mill junction": ["Beli Mutt junction"],
    "Vittal Mallya Road at UB City": ["UB City junction, Vittal Mallya Road"],
    "Nrupathunga Road": ["Nrupatunga Road"],
    "Outer Ring Road at Karthik Nagar": [
        "Outer Ring Road, Rainbow Hospital to Karthik Nagar", "Rainbow Hospital to Karthik Nagar, Outer Ring Road",
        "Outer Ring Road at Salem railway bridge (Rainbow Hospital)"],
    "KR Circle and underpass": ["KR Circle", "KR Circle underpass"],
    "Anil Kumble Circle, MG Road": [
        "Anil Kumble Circle", "Queen's Circle (Queen's statue)", "MG Road at Gandhi statue", "BRV junction",
        "Tonique junction, Kasturba Road"],
    "Seshadri Road at Freedom Park": ["Road at Freedom Park"],
    "Vidhana Soudha, Ambedkar Veedhi": [
        "Palace Road at Vidhana Soudha", "KR Circle to Vidhana Soudha and MS Building, Ambedkar Veedhi"],
    "Khoday Circle and underpass": [
        "Khoday Circle", "Khodays Circle", "Khoday's Circle underpass", "Khodays underpass"],
    "Anand Rao Circle and underpass": ["Ananda Rao Circle", "Anand Rao Circle", "Underpass near Anand Rao Circle"],
    "Okalipuram underpass": ["Okalipuram junction", "Road at Lulu Mall"],
    "Shivananda Circle and underpass": [
        "Shivananda Circle", "Shivananda Circle railway underpass", "Seshadripuram railway underpass"],
    "Sumanahalli junction": ["Sumanahalli junction, Outer Ring Road"],
    "Kamakshipalya bus stop": ["Dhananjaya Palace, Vijayanagar"],
    "Old Madras Road at Baiyappanahalli": ["NGEF signal, Old Madras Road", "Baiyappanahalli junction, Old Madras Road"],
    "Sankey Road underpass (Seven Ministers Quarters)": [
        "Sankey Road underpass at Seven Ministers Quarters", "Le Meridien underpass, Sankey Road",
        "Seven Ministers Quarters underpass (Sankey Road)"],
    "Windsor Manor underpass": [
        "Windsor Manor bridge, Sankey Road", "Windsor Manor railway underpass", "BDA junction, Ballari Road",
        "Palace Cross Road, Palace Guttahalli", "Palace Guttahalli bus stop"],
    "Sampige Road at Mantri Mall": ["Sampige Road at Mantri Mall metro station"],
    "Cantonment railway underpass": [
        "Jayamahal / Cantonment railway underpass", "Millers Road railway underpass", "Old Udaya TV junction",
        "Cantonment railway underpass, Vasanth Nagar", "Cantonment - Vasanth Nagar railway underpass"],
    "Tin Factory, Old Madras Road": ["MMT bus stop / Tin Factory"],
    "FCI Godown railway underpass, Benniganahalli": [
        "FCI Godown railway underpass", "Benniganahalli railway underpass", "Kasturinagar railway underbridge",
        "Vijinapura - FCI Godown railway underpass"],
    "Outer Ring Road at Kasturi Nagar": [
        "Outer Ring Road at Kasturi Nagar (down ramp / Grand Seasons Hotel)",
        "Outer Ring Road at Grand Seasons Hotel, Kasturi Nagar"],
    "Lingarajapuram underpass": ["Lingarajapuram flyover underpass"],
    "Ramamurthy Nagar signal, Outer Ring Road": [
        "Outer Ring Road at Ramamurthy Nagar signal", "Ramamurthy Nagar bridge, Outer Ring Road"],
    "Mekhri Circle": ["CQAL Cross to Mekhri Circle", "Jayamahal Road at Mekhri Circle"],
    "Kalyan Nagar, Outer Ring Road": [
        "Kalyan Nagar underpass, Outer Ring Road", "Kalyan Nagar junction service road, Outer Ring Road",
        "Kalyan Nagar flyover, Outer Ring Road"],
    "Horamavu underpass": ["Horamavu underpass, Outer Ring Road"],
    "Ballari Road, Sanjaynagar Cross to CBI flyover": [
        "Ballari Road at Sanjaynagar Cross", "Sanjaynagar Cross, Ballari Road", "CBI flyover, Ballari Road",
        "CBI junction flyover, Ballari Road", "Ganganagar underpass"],
    "Goraguntepalya flyover": ["Goraguntepalya flyover, Tumakuru Road"],
    "Vaddarapalya junction, Hennur Main Road": ["Vaddarapalya junction, Hennur-Bagalur Road"],
    "Geddalahalli railway underpass, Hennur": [
        "Geddalahalli railway bridge, Hennur", "Hennur-Bagalur Road railway underpass (Geddalahalli)"],
    "Jalahalli Cross, Tumakuru Road": [
        "Jalahalli Cross metro station, Tumakuru Road", "Jalahalli Cross junction, Tumakuru Road"],
    "Nagawara junction and flyover": [
        "Nagawara junction", "Nagawara flyover, Outer Ring Road", "Outer Ring Road at Manyata Tech Park"],
    "Hebbal flyover": [
        "Hebbal Circle bus stop", "Hebbal flyover and junction", "Ballari Road at Hebbal police station"],
    "Kuvempu Circle, Outer Ring Road": ["Outer Ring Road, Devinagar Cross to Kuvempu Circle"],
    "Thanisandra Main Road at Elements Mall": ["Elements Mall junction, Thanisandra Main Road"],
    "Bhadrappa Layout / Devinagar railway underpass": ["Devinagar railway underpass"],
    "Rashtrotthana junction, Thanisandra Road": [
        "Rashtrotthana flyover, Thanisandra", "Rashtrotthana flyover, Thanisandra Main Road"],
    "Vidyashilpa railway underpass": [
        "Vidyashilpa railway underpass, Yelahanka", "Vidyashilp railway underpass, Yelahanka"],
    "Kogilu Cross": ["Kogilu Cross, Ballari Road"],
}
SPOT = {alias: name for name, others in SAME.items() for alias in others}

# Flyovers so long that the source's words fix no spot, and places outside Bengaluru Urban district.
TOO_LONG = {
    "BGS flyover (KR Market - Sirsi Circle, Mysuru Road)", "BGS flyover, Mysuru Road", "Electronic City flyover",
    "Electronic City flyover (whole)", "Peenya flyover, Tumakuru Road"}
OUTSIDE = {
    "Mysuru Road at Seshagirihalli toll plaza", "Mysuru Road at Kaniminike lake",
    "Kempegowda airport terminal pick-up and drop road", "Kempegowda International Airport terminal approach road"}
