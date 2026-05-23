
dict1 = {
    "evergreen_categories": ["mobiles", "laptops", "headphones", "smartwatches", "bedsheets","casual_shoes","Chargers & Cables","earbuds","face_wash","headphones" ,"jeans" , "kitchen_appliances" ,"powerbanks","trimmers","smart_tvs","office_bags","backpacks"],
    "summer_categories": ["air_conditioners", "baby_clothes", "sunglasses", "cooler_bags" , "cotton_curtains", "cotton_kurtas","face_mist" , "flip_flops" , "mini_fans" , "moisturizers" ,"shorts"  ,"sunglasses" , "sunscreen",  "tshirts"  ,"usb_fans" , "water_bottles"],
    "rainy_categories": ["raincoats", "umbrellas", "waterproof_backpacks", "waterproof_shoes"],
    "winter_categories": ["blankets", "hoodies", "jackets", "room_heaters", "sweaters", "winter_skin_care"]
}

# -- Dict 2: Synonym mapping

dict2 = {
    "raincoats": ["raincoat","raincoats"],
    "umbrellas": ["umbrella","umbrellas"],
    "waterproof_shoes": ["waterproof shoes","waterproofshoe","waterproofshoes"],
    "waterproof_backpacks": ["waterproof backpacks","waterproofbackpacks","waterproof backpack"],
    "jackets": ["jacket","jackets"],
    "hoodies": ["hoodie","hoodies"],
    "sweaters": ["sweater","sweaters"],
    "blankets": ["blanket","blankets"],
    "room_heaters": ["room heater","room heaters"],
    "winter_skin_care": ["winter skin care","winterskincare","winter skincare"],
    "trimmers": ["trimmer","trimmers"],
    "smart_tvs": ["tvs","tv","televisions","smart tv","smart tvs","smarttv","smarttvs"],
    "office_bags": ["office bags","officebag","officebags"],
    "backpacks": ["backpack","backpacks"],
    "usb_fans":["usb fans","usbfans"],
    "tshirts": ["tshirt","tshirts"],
    "sunscreen": ["sunscreen","sunscreens","sun screen"],
    "shorts": ["shorts","short"],
    "moisturizers": ["moisturizers","moisturizer"],
    "mini_fans": ["mini fans","minifans"],
    "flip_flops": ["flipflop","flipflops","flip flops"],
    "face_mist": ["facemist","face mist"],
    "cotton_kurtas": ["kurtas","curtas","cotton kurtas","curta","kurta"],
    "cotton_curtains": ["curtains","cotton curtains","cottoncurtains"],
    "cooler_bags": ["cooler_bags","coolerbag","coolerbags","cooler bags"],
    "sunglasses": ["sunglass","sunglasses"],
    "water_bottles": ["waterbottles","water bottles","waterbottle","water bottle"],
    "baby_clothes": ["baby clothes","babyclothes"],
    "air_conditioners": ["airconditioners","air conditioners","air_conditioners","aircooler","cooler","ac"],
    "powerbanks": ["powerbank","powerbanks"],
    "kitchen_appliances": ["kitchen","kitchen appliances","kitchen items"],
    "jeans": ["jeans","jean","pants","pant"],
    "face_wash": ["facewash","face wash"],
    "earbuds": ["earbud","earbuds"],
    "Chargers & Cables": ["charger","chargers","cables","cable"],
    "casual_shoes" : ["shoes","casual shoes","casualshoes"],
    "headphones" : ["headphones","headphone"],
    "mobiles": ["mobile", "mobiles", "phone", "phones"],
    "laptops": ["laptop", "laptops"],
    "smartwatches": ["smartwatch", "smartwatches"],
    "bedsheets": ["bedsheet", "bedsheets"]
}


seasonal_categories = {
    "evergreen_categories" : {
        "mobiles": {"url": "https://www.flipkart.com/search?q=mobiles","selector_type": "class","selector_value": "jIjQ8S"},
        "laptops": {"url": "https://www.flipkart.com/search?q=laptops","selector_type": "class","selector_value": "jIjQ8S"},
        "earbuds": {"url": "https://www.flipkart.com/search?q=earbuds","selector_type": "class","selector_value": "RGLWAk"},
        "smartwatches": {"url": "https://www.flipkart.com/search?q=smartwatches","selector_type": "data-id","selector_value": "SMW"},
        "jeans": {"url": "https://www.flipkart.com/search?q=jeans","selector_type": "data-id","selector_value": "JEA"},
        "casual_shoes": {"url": "https://www.flipkart.com/search?q=casual+shoes","selector_type": "data-id","selector_value": "SHO"},
        "kitchen_appliances": {"url": "https://www.flipkart.com/search?q=kitchen+appliances","selector_type": "class","selector_value": "RGLWAk"},
        "face_wash": {"url": "https://www.flipkart.com/search?q=face+wash","selector_type": "class","selector_value": "RGLWAk"},
        "bedsheets": {"url": "https://www.flipkart.com/search?q=bedsheets","selector_type": "class","selector_value": "RGLWAk"},
        "headphones": {"url": "https://www.flipkart.com/search?q=headphones","selector_type": "class","selector_value": "RGLWAk"},
        "powerbanks": {"url": "https://www.flipkart.com/search?q=powerbanks","selector_type": "class","selector_value": "RGLWAk"},
        "Chargers & Cables": {"url": "https://www.flipkart.com/search?q=Chargers&Cables","selector_type": "class","selector_value": "RGLWAk"},
        "trimmers": {"url": "https://www.flipkart.com/search?q=trimmers","selector_type": "class","selector_value": "RGLWAk"},
        "backpacks": {"url": "https://www.flipkart.com/search?q=backpacks","selector_type": "data-id","selector_value": "BKP"},
        "office_bags": {"url": "https://www.flipkart.com/search?q=office+bags","selector_type": "data-id","selector_value": "BKP"},
        "smart_tvs": {"url": "https://www.flipkart.com/search?q=smart+tv","selector_type": "class","selector_value": "jIjQ8S"}
    },
    "summer_categories":{
        "tshirts": {"url": "https://www.flipkart.com/search?q=tshirts", "selector_type": "data-id", "selector_value": "TSH"},
        "shorts": {"url": "https://www.flipkart.com/search?q=shorts+men+women", "selector_type": "data-id", "selector_value": "SRT"},
        "cotton_kurtas": {"url": "https://www.flipkart.com/search?q=cotton+kurtas", "selector_type": "data-id", "selector_value": "KTA"},
        "cooler_bags": {"url": "https://www.flipkart.com/search?q=cooler+bags", "selector_type": "class", "selector_value": "RGLWAk"},
        "sunglasses": {"url": "https://www.flipkart.com/search?q=sunglasses", "selector_type": "data-id", "selector_value": "SGL"},
        "flip_flops": {"url": "https://www.flipkart.com/search?q=flip+flops", "selector_type": "data-id", "selector_value": "SFF"},
        "air_conditioners": {"url": "https://www.flipkart.com/search?q=air+conditioners", "selector_type": "class", "selector_value": "jIjQ8S"},
        "air_coolers": {"url": "https://www.flipkart.com/search?q=air+coolers", "selector_type": "class", "selector_value": "RGLWAk"},
        "usb_fans": {"url": "https://www.flipkart.com/search?q=mini+usb+fans", "selector_type": "class", "selector_value": "RGLWAk"},
        "sunscreen": {"url": "https://www.flipkart.com/search?q=sunscreen", "selector_type": "class", "selector_value": "RGLWAk"},
        "face_mist": {"url": "https://www.flipkart.com/search?q=face+mist", "selector_type": "class", "selector_value": "RGLWAk"},
        "moisturizers": {"url": "https://www.flipkart.com/search?q=non+greasy+moisturizer", "selector_type": "class", "selector_value": "RGLWAk"},
        "cooling_bedsheets": {"url": "https://www.flipkart.com/search?q=cooling+bedsheets", "selector_type": "class", "selector_value": "RGLWAk"},
        "cotton_curtains": {"url": "https://www.flipkart.com/search?q=cotton+curtains", "selector_type": "class", "selector_value": "RGLWAk"},
        "water_bottles": {"url": "https://www.flipkart.com/search?q=insulated+water+bottle", "selector_type": "class", "selector_value": "RGLWAk"},
        "baby_clothes": {"url": "https://www.flipkart.com/search?q=summer+baby+clothes", "selector_type": "data-id", "selector_value": "KPB"},
        "mini_fans": {"url": "https://www.flipkart.com/search?q=portable+mini+fans", "selector_type": "class", "selector_value": "RGLWAk"}
    },
    "winter_categories": {
        "jackets": {"url": "https://www.flipkart.com/search?q=jackets", "selector_type": "data-id", "selector_value": "JCK"},
        "hoodies": {"url": "https://www.flipkart.com/search?q=hoodies", "selector_type": "data-id", "selector_value": "SWS"},
        "sweaters": {"url": "https://www.flipkart.com/search?q=sweaters", "selector_type": "data-id", "selector_value": "SWT"},
        "blankets": {"url": "https://www.flipkart.com/search?q=blankets", "selector_type": "class", "selector_value": "RGLWAk"},
        "room_heaters": {"url": "https://www.flipkart.com/search?q=room+heater", "selector_type": "class", "selector_value": "RGLWAk"},
        "winter_skin_care": {"url": "https://www.flipkart.com/search?q=winter+skin+care", "selector_type": "class", "selector_value": "RGLWAk"}
    },
    "rainy_categories": {
        "umbrellas":{"url":"https://www.flipkart.com/search?q=umbrellas","selector_type":"class","selector_value":"RGLWAk"},
        "raincoats":{"url":"https://www.flipkart.com/search?q=raincoats","selector_type":"data-id","selector_value":"RNC"},
        "waterproof_shoes":{"url":"https://www.flipkart.com/search?q=waterproof+shoes","selector_type":"data-id","selector_value":"SHO"},
        "waterproof_backpacks":{"url":"https://www.flipkart.com/search?q=waterproof+backpacks","selector_type":"data-id","selector_value":"BKP"}
    }
}

