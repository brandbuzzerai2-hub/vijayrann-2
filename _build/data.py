"""Content for The Vijayran Palace site (edit text/images here)."""
LIVE = "https://www.royalquestresorts.com/wp-content/uploads/"
SITE = "https://www.royalquestresorts.com/"
BOOK = "https://www.swiftbook.io/inst/#home?propertyId=622MTqtrrTvISYL6ULEQBTI2zhv8o6h6TcrQI2OTA=&JDRN=Y"
BOOK_STAAH = "https://staahmax.staah.net/be/indexpackdetail?propertyId=MzEzMA==&individual=true"
PHONE_ROOMS, PHONE_EVENTS, PHONE_PACKAGES = "+91 99998 22609", "+91 99991 63809", "+91 99997 66809"
TEL_ROOMS, TEL_EVENTS, TEL_PACKAGES = "+919999822609", "+919999163809", "+919999766809"
EMAIL, EMAIL_SALES = "resv@royalquestresorts.com", "sales@royalquestresorts.com"
ADDRESS = "NH-8, Kukas, Village Kacherawala, Jaipur, Rajasthan 302028, India"
# Exact Sujan fonts (Minion Pro + Brandon Grotesque) via Adobe Fonts.
# Create a Web Project at fonts.adobe.com with "Minion Pro" (Regular 400, Italic) and
# "Brandon Grotesque" (Light 300, Regular 400), then paste the project ID here (e.g. "abc1def").
ADOBE_FONTS_KIT = ""
SOCIAL = [("Instagram", "https://www.instagram.com/vijayranresorts/"), ("Facebook", "https://www.facebook.com/vijayranresorts/"),
          ("YouTube", "https://www.youtube.com/channel/UCkOLuu3C4PpCjX_KS8nZ5zg"), ("Pinterest", "https://in.pinterest.com/vijayranresorts/"),
          ("X", "https://twitter.com/vijayranresorts")]
# ------------------------------------------------------------------ content
ROOMS = [
 dict(slug="presidential-villas", name="Presidential Villas", short="Private pool & garden", count="5 villas",
  hero="zip-stays/pv-twilight-villa.jpg", panel="zip-stays/pv-master-bed.jpg", card="zip-stays/pv-plunge-day.jpg",
  seo="Presidential Villas with Private Pool in Jaipur | The Vijayran Palace",
  desc="Discover true extravagance at our Presidential Villas in Jaipur, each with its own private pool and garden, at The Vijayran Palace heritage resort.",
  lead="Monarch-like comfort, with a private pool and garden of your own.",
  body=["Our Presidential Villas offer a world-class experience of the finest luxuries and supreme comfort. Tasteful interiors, fine tapestry, lavish furniture and aesthetically pleasing art décor take you into a new world, where you cannot help but fall in love with The Vijayran Palace.",
        "Every villa comes with an attached swimming pool and garden, so you can spend your holiday in privacy and luxury amid beautiful surroundings. Traditional charm with monarch-like comfort indeed."],
  facts=["5 villas in this category","Private swimming pool & garden","Living room with sofa-cum-bed","Master bedroom","Spacious shower areas & bathtub","Outdoor garden seating","Mini bar","Air conditioned","Wi-Fi, iron & board on request"],
  gallery=["zip-stays/pv-plunge-day.jpg","zip-stays/pv-dine-pool.jpg","zip-stays/pv-master-bed.jpg","zip-stays/pv-dome-suite.jpg","zip-stays/pv-bath.jpg"]),
 dict(slug="terrace-haveli-suites", name="Terrace Haveli Suites", short="Sunset terraces & outdoor dining", count="5 suites",
  hero="zip-stays/terrace-outdoor.jpg", panel="zip-stays/terrace-bed.jpg", card="zip-stays/terrace-outdoor.jpg",
  seo="Terrace Haveli Suites | Luxury Suites in Jaipur | The Vijayran Palace",
  desc="Classic haveli suites with a sprawling private terrace and outdoor dining area, overlooking the Aravalli hills at The Vijayran Palace, Jaipur.",
  lead="Beautiful sunsets and a view to remember, from your own terrace.",
  body=["Beautiful sunsets, refreshing weather and gorgeous green surroundings: a spectacular view right from the terrace of your Haveli Suite. Embracing the atithi devo bhava (the guest is God) spirit of Indian hospitality, The Vijayran Palace brings you its finest Terrace Haveli Suites.",
        "Each suite is accompanied by a sprawling terrace with an attached outdoor dining area, for a home-away-from-home feel and gorgeous views of the hills."],
  facts=["5 suites available","Private attached terrace","Outdoor seating & dining on the terrace","King-size bed","Air conditioned","Wi-Fi, iron & board on request"],
  gallery=["zip-stays/terrace-outdoor.jpg","zip-stays/terrace-bed.jpg","zip-stays/terrace-bath.jpg","2021/05/tr-02.jpg","2021/04/Haveli-Terrace-Suite.jpg"]),
 dict(slug="courtyard-haveli-suites", name="Courtyard Haveli Suites", short="Private garden courtyards", count="11 suites · 1,345 sq ft",
  hero="zip-stays/courtyard-outdoor.jpg", panel="zip-stays/courtyard-bed.jpg", card="zip-stays/courtyard-outdoor.jpg",
  seo="Courtyard Haveli Suites | Family Suites in Jaipur | The Vijayran Palace",
  desc="Grand 1,345 sq ft suites with a private garden courtyard. Old-world charm and modern amenities at The Vijayran Palace, Jaipur.",
  lead="The perfect blend of glorious old-world charm and modern comfort.",
  body=["If you have ever wondered how a king would feel, sitting in a private courtyard beside his majestic room deciding what to have for dinner, the Courtyard Haveli Suite is for you.",
        "We bring you the tranquillity of a rejuvenating getaway with the finest hospitality. A serene evening under a starry sky and fairy lights, dining with your loved ones, is an experience worth splurging on. Every Courtyard Haveli Suite has its own private garden courtyard."],
  facts=["11 suites available","1,345 sq ft each","Private garden courtyard","Outdoor seating","King-size bed","Bathtub","Air conditioned","Wi-Fi, iron & board on request"],
  gallery=["zip-stays/courtyard-outdoor.jpg","zip-stays/courtyard-bed.jpg","zip-stays/courtyard-bath.jpg","2021/05/cou-02.jpg","2021/05/courtyard4.png"]),
 dict(slug="balcony-haveli-suites", name="Balcony Haveli Suites", short="Aangan-style courtyards & sunrise views", count="6 suites · 800 sq ft",
  hero="zip-stays/balcony-terrace.jpg", panel="zip-stays/balcony-bedroom.jpg", card="zip-stays/balcony-sitout.jpg",
  seo="Balcony Haveli Suites | Luxury Resort in Jaipur | The Vijayran Palace",
  desc="800 sq ft Balcony Haveli Suites with a capacious aangan-style courtyard and mountain sunrise views at The Vijayran Palace, Jaipur.",
  lead="Enjoy the drizzle, the breeze and the dawn in an aangan of your own.",
  body=["Our Balcony Haveli Suites are for guests who wish to enjoy the drizzle in a capacious aangan-style courtyard within their own suite. Feel the cool breeze, the mesmerising dusk and the enigma of a lovely dawn.",
        "Rise before the sun, step into the courtyard of your suite, surrounded by mountains, and watch a glorious sunrise unfold right before your eyes. It is more magical than it sounds."],
  facts=["6 suites available","800 sq ft each","Aangan-style private courtyard","King-size bed","Bathtub","Mini bar","Air conditioned","Wi-Fi, iron & board on request"],
  gallery=["zip-stays/balcony-sitout.jpg","zip-stays/balcony-terrace.jpg","zip-stays/balcony-bedroom.jpg","zip-stays/balcony-lounge.jpg","zip-stays/balcony-washroom.jpg"]),
 dict(slug="jharoka-haveli-suites-2", name="Jharoka Haveli Suites", short="Hand-carved jharokas", count="4 suites · 600 sq ft",
  hero="zip-stays/jharokha-palace-facade.jpg", panel="zip-stays/jharokha-kamalbagh-bed.jpg", card="zip-stays/jharokha-kamalbagh-nook.jpg",
  seo="Jharokha Haveli Suites | Resorts in Jaipur for Families | The Vijayran Palace",
  desc="Luxury haveli suites with beautifully carved jharokhas, inspired by Mughal art, at The Vijayran Palace near Jaipur.",
  lead="Step into a Mughal miniature, framed by your own carved jharoka.",
  body=["Remember the Mughal paintings where a queen and her king stand in a beautifully carved jharoka, lost in the sonnets sung by nature? At The Vijayran Palace's Jharoka Haveli Suites, you can be that king or queen.",
        "A beautifully carved jharoka accompanies each luxurious suite, framing breathtaking views of the lush green surroundings, a scene straight out of a period drama and a beautiful setting for photographs."],
  facts=["4 suites available","600 sq ft each","Carved jharoka balcony","King-size bed","Bathtub","Multipurpose table","Electronic safe & mini bar","Air conditioned","Wi-Fi, iron & board on request"],
  gallery=["zip-stays/jharokha-kamalbagh-nook.jpg","zip-stays/jharokha-kamalbagh-bed.jpg","zip-stays/jharokha-twin-arches.jpg","zip-stays/jharokha-bay-seat.jpg","zip-stays/jharokha-bath.jpg"]),
 dict(slug="haveli-room-twin-bed", name="Haveli Rooms", short="King-size or twin beds, thoughtfully priced", count="4 rooms · 450 sq ft",
  hero="zip-stays/haveli-twin-bed.jpg", panel="2021/05/havali.jpg", card="zip-stays/haveli-twin-bed.jpg",
  seo="Haveli Rooms with King or Twin Beds | Heritage Resort Jaipur | The Vijayran Palace",
  desc="Comfortable 450 sq ft Haveli Rooms with king-size spring beds or twin beds: the heritage luxury of The Vijayran Palace, Jaipur, for every budget.",
  lead="A royal weekend for every budget.",
  body=["We understand that not every holiday is the same, and sometimes you want to steal a weekend for yourself on a thoughtful budget. Available with either a plush king-size spring bed or twin beds, our Haveli Rooms bring spectacular Aravalli views and warm hospitality within easy reach.",
        "Everyone deserves a beautiful, relaxing holiday, and budget should never be the constraint. Welcome to The Vijayran Palace. We await your arrival."],
  facts=["4 rooms available","450 sq ft each","King-size spring bed or twin beds","Multipurpose table","Electronic safe & mini bar","Air conditioned","Wi-Fi, iron & board on request"],
  gallery=["zip-stays/haveli-twin-bed.jpg","zip-stays/haveli-twin-bath.jpg","2021/05/havali.jpg","2021/04/Haveli-Room-with-Twin-Bed.jpg"]),
]

EXPERIENCES = [
 ("Morning Yoga", "activities/morning-yoga.jpg", "Guided morning yoga in our outdoor spaces, with birdsong and the pleasant Aravalli air waiting to embrace you."),
 ("Rang Mahal Spa & Wellness", "activities/rang-mahal-spa.jpg", "Rejuvenating sixty-minute holistic and contemporary spa therapies in tranquil heritage suites—featured as a complimentary courtesy in our signature stay packages."),
 ("Rajasthani Folk Evenings", "activities/folk-kalbelia.jpg", "An evening of music, dance and festivity: the Ravanahatha, Kalbeliya and Ghoomar, performed under the stars."),
 ("Ambar Taal Pool", "2021/06/ambertallpool-img.jpg", "An early-morning swim or a late evening by our infinity-edge pool. Water volleyball for the family and splashing fun for the children."),
 ("Elephant Ride & Lunch", "activities/elephant-amber.jpg", "A short drive into the scenic hills of Amer: feed the elephants, ride through the hills, spot birds and enjoy local delicacies."),
 ("Horse Riding", "2021/06/horse-img.jpg", "Well-trained, friendly Marwari horses for a safe and thrilling ride, from pony rides for children to carriage rides for couples."),
 ("Camel Ride", "activities/camel-caravan.jpg", "Experience the authenticity of Rajasthan on a camel ride through the Aravalli hills."),
 ("Open Jeep Safari", "activities/jeep-safari.jpg", "Off-road jeeps take you out to encounter the wild animals and birds of Rajasthan."),
 ("Heritage & Village Walks", "2021/05/jaipur.jpg", "Walk to nature and village life near Amber Fort and Nahargarh, and discover the traditions of rural Rajasthan."),
 ("Countryside Cycling", "activities/countryside-cycling.jpg", "Pedal along quiet Kukas foothill trails, wild khejri groves and scenic mountain lanes in the crisp morning or golden-hour breeze."),
 ("Bird Watching", "activities/bird-watching.jpg", "More than 150 varieties of birds in their natural habitat: a quiet joy for every nature lover."),
]

ATTRACTIONS = [
 ("Amber Fort", "2021/05/AmberFort.jpg", "Explore the rich traditions of the Rajput rulers at Amber Fort, close to The Vijayran Palace. The fort still stands as a perfect picture of ancient Indian architecture."),
 ("Hawa Mahal", "2021/05/HawaMahal.jpg", "The 'Palace of Winds', a five-storey façade shaped like a crown, is Jaipur's most famous landmark and a window into the heritage of the Rajputs."),
 ("City Palace", "2021/05/CityPalace.jpg", "A delightful fusion of Mughal and Rajasthani architecture covering nearly a seventh of the walled city. Don't miss the City Palace Museum."),
 ("Birla Lakshmi Narayan Temple", "2021/05/NarayanTemple.jpg", "Built of white marble, Birla Mandir dominates the skyline of south Jaipur."),
 ("Gaitore Cenotaphs", "2021/05/Gaitore.jpg", "The royal cremation ground of the Kachhwaha kings, set in a narrow valley on the Jaipur–Amer road, with exquisite chhatris in Rajput style."),
]

DINING = [
 ("Fine Dining", "2021/05/dining-01.jpg", "Our restaurant speaks of a bygone regal era through its tastefully decorated interiors, fine tapestry and exquisite miniature artwork, one of Rajasthan's finest gifts to art."),
 ("Dinner under the Sky", "2021/05/dining-02.jpg", "A magical evening under the stars, with a lavish spread of delicacies and the scent of evening primroses."),
 ("In-Room Dining", "2021/05/dining-3.jpg", "After a long day of activities and sightseeing, pick up the menu and our kitchen will bring a lavish dinner to your room."),
 ("A Curated Romantic Dinner", "2021/05/dining-04.jpg", "Tables strewn with roses, aromatic candles and candlelight with a Mughal-e-Azam feel. Let us know a day in advance."),
 ("Poolside Dinner", "2021/05/dining-05.jpg", "A scrumptious dinner by the pool, a gentle breeze and the cherished company of the people you love."),
]

VENUES = [("Vijayran Mahal Bagh","1,000–1,500","Front lawn"),("Rang Mahal","400–500","Inbuilt stage with heritage backdrop & gardens"),
          ("Raj Mahal","250–300","Grand banquet"),("Char Bagh","200–250","Fountain square"),("Trantal","150–200","Main swimming pool area"),
          ("Royal Courtyard","100–150","Banquet hall / fountain area"),("Haveli Chowk","100–150","Haveli central area")]

GALLERY = ["2021/06/Main-Gate.jpg","2021/06/g2.jpg","2021/06/g3.jpg","2021/06/g4.jpg","2021/06/g5.jpg","2021/06/g6.jpg","2021/06/g7-scaled.jpg",
           "2021/06/g8.jpg","2021/06/g9.jpg","2021/06/g10.jpg","2021/06/g11.jpg"]
GALLERY_ALT = ["Main gate of The Vijayran Palace","Destination wedding at The Vijayran Palace","The Vijayran Palace by Royal Quest Resorts","Wedding at The Vijayran Palace",
               "Wedding celebrations at The Vijayran Palace","Wedding venue, The Vijayran Palace","Heritage architecture at The Vijayran Palace","Pre-wedding shoot location",
               "Day outing at The Vijayran Palace","Wedding palace in Rajasthan","Pre-wedding shoot at The Vijayran Palace"]

WEDDING_GALLERY = [
 ("mandap", "Mandap & Decor", "wedding-drive/mahalbagh-ceremony-night.jpg", "Candlelit royal courtyard ceremony beneath illuminated palace walls"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-court-twilight.jpg", "Blue-hour Sangeet dinner gala overlooking the palace facade"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/haldi-peacock-portal.jpg", "Marigold peacock archway framing the sunlit palace path"),
 ("prewed", "Pre-Wedding", "wedding-drive/prewed-arches.jpg", "Crimson silk pre-wedding portrait framed by triple sandstone arches"),
 ("mandap", "Mandap & Decor", "wedding-drive/mahalbagh-mandap-night.jpg", "Draped floral mandap entrance facing the illuminated Mahal Bagh"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/haldi-floral-arch.jpg", "Yellow & ivory floral wedding arch overlooking the Aravalli hills"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-chandelier-gate.jpg", "Crystal chandelier Sangeet entrance archway at night"),
 ("prewed", "Pre-Wedding", "wedding-drive/prewed-checkered-aerial.jpg", "Aerial pre-wedding twirl across Haveli Chowk marble square"),
 ("mandap", "Mandap & Decor", "wedding-drive/courtyard-red-carpet.jpg", "Red-carpet pheras walkway beneath canopy strings of light"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-fairylight-tunnel.jpg", "Twinkling fairy-lit botanical passage into Sangeet lawns"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/courtyard-lounge-haldi.jpg", "White-draped Mehendi & Haldi lounge beneath chhatri domes"),
 ("mandap", "Mandap & Decor", "wedding-drive/rajmahal-chandelier-dome.jpg", "Couple beneath botanical fresco dome & crystal chandelier inside Raj Mahal"),
 ("prewed", "Pre-Wedding", "wedding-drive/prewed-teal-fresco.jpg", "Hand-painted turquoise Sheesh chamber pre-wedding frame"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-buffet-glow.jpg", "Illuminated royal banquet dining stations for gala evenings"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/haldi-saffron-mandap.jpg", "Saffron canopy & floral brass platters arranged for Haldi"),
 ("mandap", "Mandap & Decor", "wedding-drive/dusk-mandap-chandelier.jpg", "Dusk chandelier pavilion overlooking the illuminated palace wing"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-velvet-lounge.jpg", "Sapphire velvet lounge pavilions with brass arch lanterns"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/haldi-poolside-parasols.jpg", "Block-printed yellow parasols beside Ambar Taal infinity pool"),
 ("prewed", "Pre-Wedding", "wedding-drive/prewed-shadow-gallery.jpg", "Sunlit sandstone colonnade shadows across checkered marble gallery"),
 ("mandap", "Mandap & Decor", "wedding-drive/courtyard-chiavari-seating.jpg", "Gold courtyard ceremony seating framed by heritage jharokhas"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/haldi-marigold-backdrop.jpg", "Sculptural marigold portrait backdrop on the upper terrace"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-truss-stage.jpg", "Open-air Rang Mahal musical stage beneath illuminated palace facade"),
 ("prewed", "Pre-Wedding", "wedding-drive/prewed-balcony-frame.jpg", "Sun-washed carved sandstone balcony pre-wedding embrace"),
 ("mandap", "Mandap & Decor", "wedding-drive/palace-crest-night-feast.jpg", "Royal wedding crest banners framing the night banquet lawn"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/haldi-terrace-brunch.jpg", "Morning Haldi brunch under block-printed Rajasthan umbrellas"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-floral-sofa.jpg", "Starlit floral stage seating under midnight Aravalli skies"),
 ("prewed", "Pre-Wedding", "wedding-drive/couple-courtyard-sunset.jpg", "Golden-hour Haveli Chowk courtyard couple portrait"),
 ("mandap", "Mandap & Decor", "wedding-drive/courtyard-floral-canopy.jpg", "Suspended crimson floral strings cascading through the palace court"),
 ("sangeet", "Sangeet Nights", "wedding-drive/sangeet-palace-reception.jpg", "Cocktail tables arranged across moonlit sandstone steps"),
 ("haldi", "Haldi & Mehendi", "wedding-drive/haldi-rose-petals.jpg", "Haldi vessel surrounded by fresh rose petals for morning rituals"),
 ("prewed", "Pre-Wedding", "wedding-drive/couple-lantern-twilight.jpg", "Candlelit string-light twilight silhouette of bride & groom"),
 ("prewed", "Pre-Wedding", "wedding-drive/couple-chandelier-hall.jpg", "Evening couple portrait beneath crystal chandeliers in Raj Mahal"),
]

FAQ = [
 ("Where exactly is The Vijayran Palace?", "In Kukas, on NH-8 near Jaipur, in the Aravalli hills about 12 km north of Amber Fort. Address: " + ADDRESS + "."),
 ("What are the check-in and check-out times?", "Check-in is at 2:00 PM and check-out is at 11:00 AM."),
 ("How do I reserve my accommodation?", "Book online through our reservation engine or call us directly. A reservation is confirmed once the advance payment is received; you may then email us the payment details."),
 ("What is the booking and cancellation policy?", "100% advance payment must be received 10 days before the check-in date. Cancellations made within 10 days of check-in are charged 100% and are non-refundable."),
 ("What payment methods are accepted?", "Cash, credit card, debit card and bank transfer. Travellers' cheques and personal cheques are not accepted."),
 ("Is vegetarian food available?", "Yes, a wide selection of vegetarian dishes is available at our restaurant, and we can prepare Jain meals on request."),
 ("Is there Wi-Fi?", "Yes, Wi-Fi is available across the resort and you are welcome to work from your room."),
 ("What safety precautions apply during safaris?", "Adventure activities carry inherent risk, and The Vijayran Palace accepts no liability arising from them. Please bring your own hat for jeep and camel safaris and keep children supervised."),
 ("What hygiene and safety standards are followed at the palace?", "Every suite, villa and public courtyard is sanitized daily with WHO-recommended hospital-grade protocols. The Vijayran Palace holds an 8.7 Outstanding Hygiene & Safety certification."),
]

REVIEWS = [
 ("Perfect place to spend your weekend far from the city's chaotic life. Beautiful property, helpful staff and amazing food. Special thanks to the restaurant team for accommodating our kids' choices. A Presidential Villa with a private swimming pool and lawn is icing on the cake.", "Noopur Sharma"),
 ("We are so glad to have had such a positive experience at this heritage palace. The staff was helpful and courteous, the swimming pool was amazing, and our spacious room looked out onto a beautiful view of the hills.", "Amandeep Kaur"),
 ("A venue for a destination marriage that feels like a dream come true. Beautiful lawns, well-appointed rooms and an old traditional palace look paired with every modern amenity.", "Nidhi B"),
 ("I visited with my family for a single day, and with the warmth of the hospitality we extended our stay to two nights. Even our bespoke Jain meals were prepared to perfection.", "Aditya G"),
 ("VijayRan made a Vijay on our hearts! We were overwhelmed by the warmth of the staff, loved the lavish morning breakfast spread, and danced our hearts out to Sunday night Rajasthani folk music.", "Vaibhava Chhabra"),
 ("Stayed across Courtyard and Jharoka Haveli Suites with two families—palatial exteriors, serene infinity pool, horse riding, cycling and genuinely humble service from arrival to farewell.", "Sandeep & Family"),
]

PRESS = [
 {
  "pub": "ELLE India",
  "tag": "Travel & Lifestyle",
  "date": "September 2025",
  "title": "A Royal Sojourn: Inside The Vijayran Palace",
  "summary": "From traditional Rajasthani thalis and organic estate harvests to floating breakfast trays beside the Aravalli hills.",
  "url": "https://elle.in/travel/a-royal-sojourn-inside-the-vijayran-palace-10492968",
  "cover": "assets/img/press/elle-india.jpg",
 },
 {
  "pub": "ET Now Luxe",
  "tag": "Residences & Film",
  "date": "September 2026",
  "title": "Inside Vijayran Palace: Jaipur’s Private-Pool Presidential Sanctuary",
  "summary": "Step inside the walled private-pool Presidential Suites and sandstone courtyards prized by visiting cinema casts in Kukas.",
  "url": "https://www.etnownews.com/et-now-luxe/bobby-deol-in-jaipur-for-aashram-season-4-inside-vijayran-palace-where-a-presidential-suite-with-private-pool-and-garden-costs-rs-43000-a-night-article-156253637",
  "cover": "assets/img/press/et-now-luxe.jpg",
 },
 {
  "pub": "The Times of India",
  "tag": "Hospitality Spotlight",
  "date": "February 2025",
  "title": "Hospitality Industry Gets a Boost with Ashish Chaudhary’s Approach",
  "summary": "Profiling founder Ashish Chaudhary on uniting classic Rajputana palace proportions with quiet luxury in Rajasthan.",
  "url": "https://timesofindia.indiatimes.com/life-style/spotlight/hospitality-industry-gets-a-boost-with-ashish-chaudharys-innovative-approach/articleshow/118384135.cms",
  "cover": "assets/img/press/times-of-india.jpg",
 },
 {
  "pub": "Republic World",
  "tag": "Heritage & Screens",
  "date": "February 2025",
  "title": "Setting New Standards of Luxury Heritage Hospitality in Rajasthan",
  "summary": "How Vijayran Resorts pairs sandstone architecture and destination weddings with acclaimed backdrops for Matsya Kaand and Mismatched.",
  "url": "https://www.republicworld.com/initiatives/young-entrepreneur-ashish-chaudhary-sets-new-standards-of-luxury-in-rajasthan",
  "cover": "assets/img/press/republic-world.jpg",
 },
 {
  "pub": "WeddingSutra",
  "tag": "Real Weddings",
  "date": "Featured Story",
  "title": "Sonia & Akshit — Royal Destination Wedding in Jaipur",
  "summary": "Sunlit sandstone arches, sangeet fireworks, and traditional ceremonies celebrated at The Vijayran Palace.",
  "url": "https://weddingsutra.com/real-weddings/featured-weddings/sonia-and-akshit-jaipur/",
  "cover": "assets/img/press/weddingsutra.jpg",
 },
]

PRESS_OUTLETS = [
 ("ELLE India", "https://elle.in/travel/a-royal-sojourn-inside-the-vijayran-palace-10492968", "assets/img/press/logos/elle-india.png", "1.65rem"),
 ("The Times of India", "https://timesofindia.indiatimes.com/life-style/spotlight/hospitality-industry-gets-a-boost-with-ashish-chaudharys-innovative-approach/articleshow/118384135.cms", "assets/img/press/logos/times-of-india.png", "1.05rem"),
 ("ET Now", "https://www.etnownews.com/et-now-luxe/bobby-deol-in-jaipur-for-aashram-season-4-inside-vijayran-palace-where-a-presidential-suite-with-private-pool-and-garden-costs-rs-43000-a-night-article-156253637", "assets/img/press/logos/et-now.png", "1.2rem"),
 ("Republic World", "https://www.republicworld.com/initiatives/young-entrepreneur-ashish-chaudhary-sets-new-standards-of-luxury-in-rajasthan", "assets/img/press/logos/republic.svg", "1.15rem"),
 ("WeddingSutra", "https://weddingsutra.com/real-weddings/featured-weddings/sonia-and-akshit-jaipur/", "assets/img/press/logos/weddingsutra.png", "1.75rem"),
]

