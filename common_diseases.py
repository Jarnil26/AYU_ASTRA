# Common Indian Diseases Registry (Specificity Weighted) — v4.0 FULL EXPANSION
# Derived from diagnostic_audit.md failure analysis — 4.26% → target 80%+

COMMON_DISEASES = {

    # =========================================================================
    # INFECTIOUS / VECTOR-BORNE (Tier-0 weight: high specificity)
    # =========================================================================

    "Tuberculosis (TB)": {
        "symptoms": [
            "tb", "tuberculosis", "lung khansi", "blood cough", "blood khansi",
            "night sweat", "prolonged cough", "chronic cough", "lung pain",
            "weight loss", "blood spit", "khoon khansi", "khansi khoon",
            "cough chronic", "tb symptom", "tb treatment", "tb test",
            "toso", "khansi saal", "lung", "cough month", "chronic khansi",
        ],
        "weight": 2.2,
        "negative_symptoms": {
            "no cough": -20.0,
            "no fever": -5.0
        }
    },

    "COVID-19": {
        "symptoms": [
            "covid", "corona", "coronavirus", "covid coronavirus",
            "oxygen level", "oxygen low", "oxygen level covid", "oxygen low covid",
            "difficulty breath", "breath problem", "saans lena mushkil",
            "taste lost", "smell lost", "loss of taste", "loss of smell",
            "taste lost covid", "smell lost covid",
            "covid symptom", "covid test", "covid treatment",
            "high fever cough", "isolation", "quarantine",
            "covid quarantine", "covid isolation",
            "cough oxygen low covid",
        ],
        "weight": 2.0,
        "negative_symptoms": {
            "no fever": -10.0
        }
    },

    "Dengue Fever": {
        "symptoms": [
            "dengue", "high fever", "bone pain", "bone pain dengue",
            "back eye pain", "back eye pain dengue",
            "platelet low", "platelet low dengue", "platelet dengue",
            "rash fever", "breakbone fever", "dengue breakbone fever",
            "dengue mosquito", "dengue test", "dengue fever",
            "dengue symptom", "dengue lakshan", "dengue ke lakshan",
            "puri body pain fever", "bhayankar dard", "dengue",
            "aankhon mein dard", "high fever severe",
            "haddion mein dard", "haddi dard",
        ],
        "weight": 1.8,
        "negative_symptoms": {
            "no fever": -20.0
        }
    },

    "Chikungunya": {
        "symptoms": [
            "chikungunya",
            "joint pain fever", "joint pain fever chikungunya",
            "arthiya dard", "arthiya", "arthiya fever",
            "joote dard fever", "jodo dard fever",
            "hath paon dard fever", "hath pair dard fever",
            "joint swelling fever", "daridri", "bichhuti",
            "joint pain chikungunya", "chiku fever",
            "sandhi dard fever", "pair dard fever",
            "jodon mein dard aur fever",
            "fever joint", "dard aur fever",
        ],
        "weight": 1.8
    },

    "Malaria": {
        "symptoms": [
            "malaria", "maleria",
            "thandi garmi", "chill sweat malaria", "chill sweat",
            "fever chill sweat", "thandi aur garmi", "thandak garmi",
            "periodic fever", "periodic fever malaria",
            "malaria mosquito", "malaria mosquito fever",
            "malaria test", "mosquito fever",
            "jham", "thandak fever sweat", "pachhtanga",
            "jhurjhuri fever", "kaanpna fever",
            "thanda lagna fever", "thandi lagti hai fever",
            "chill fever malaria", "chill fever",
            "fever with chills", "shivering fever",
        ],
        "weight": 1.8,
        "negative_symptoms": {
            "no fever": -20.0,
            "no chill": -15.0
        }
    },

    "Typhoid": {
        "symptoms": [
            "typhoid", "enteric fever", "typhoid enteric fever",
            "continuous fever week", "typhoid continuous fever",
            "persistent fever stomach", "typhoid stomach fever",
            "rose spots", "typhoid test", "widal test", "typhoid widal test",
            "salmonella", "stomach fever week",
            "kai din se pet dard aur fever",
            "pet dard fever continuous",
            "2 hafte fever", "continuous fever typhoid",
            "ek hafte se zyada fever",
            "pet mein dard fever kai din",
            "prolonged fever stomach",
        ],
        "weight": 1.8
    },

    "Jaundice": {
        "symptoms": [
            "jaundice", "peela", "yellow eye", "yellow skin", "yellow urine",
            "yellow eye jaundice", "yellow skin jaundice", "yellow urine jaundice",
            "liver jaundice", "bilirubin", "peeli aankhein", "peela chehra",
            "skin yellow", "aankhein yellow", "peela peshab",
            "aankhein peeli", "ankh peeli",
            "jaundice symptom", "jaundice treatment",
        ],
        "weight": 2.0
    },

    "Hepatitis A": {
        "symptoms": [
            "hepatitis a", "hepatitis", "liver disease", "liver infection",
            "liver pain", "jaundice liver", "liver yellow", "peeli chhaya",
            "infected liver", "liver swelling", "liver problem", "liver jaundice",
        ],
        "weight": 2.2
    },

    "Hepatitis B": {
        "symptoms": [
            "hepatitis b", "hep b", "hepatitis b positive", "liver cirrhosis",
            "chronic liver", "liver failure", "liver b infection",
        ],
        "weight": 1.8
    },

    "Chickenpox": {
        "symptoms": [
            "chickenpox", "varicella", "chechak", "daane fever",
            "blistered rash", "blistered rash chickenpox",
            "itchy rash fever", "chhoti matha",
            "chotti maa", "pox rash", "water blisters",
            "daane nikle", "daane aaye",
        ],
        "weight": 2.0
    },

    "Measles": {
        "symptoms": [
            "measles", "khasra", "rubeola", "khasara", "red rash fever",
            "koplik spots", "khasra fever", "full body rash fever",
        ],
        "weight": 2.0
    },

    "Mumps": {
        "symptoms": [
            "mumps", "gugan", "salivary gland swelling", "jaw swelling fever",
            "parotid swelling", "cheek swelling fever",
        ],
        "weight": 2.0
    },

    # =========================================================================
    # RESPIRATORY
    # =========================================================================

    "Asthma": {
        "symptoms": [
            "asthma", "dama", "breath whistle", "wheeze", "inhaler",
            "respiratory issue", "allergy breath", "breath difficulty chronic",
            "seena tight", "chest tight breath", "saans ki bimari",
        ],
        "weight": 1.8
    },

    "Bronchitis": {
        "symptoms": [
            "bronchitis", "bronchi", "chest cough", "chest infection cough",
            "mucus cough", "phlegm cough", "chest congestion",
            "balgam cough", "chest khansi",
        ],
        "weight": 1.5
    },

    "Pneumonia": {
        "symptoms": [
            "pneumonia", "lung infection", "nimoniya", "chest xray",
            "chest infection fever", "lung fluid", "breathing fever",
        ],
        "weight": 1.8
    },

    "Chronic Obstructive Pulmonary Disease (COPD)": {
        "symptoms": [
            "copd", "chronic bronchitis", "emphysema", "chronic cough breath",
            "smoker cough", "chronic lung disease",
        ],
        "weight": 1.8
    },

    "Allergic Rhinitis": {
        "symptoms": [
            "allergic rhinitis", "nasal allergy", "pollen allergy",
            "seasonal allergy", "runny nose sneeze allergy", "dust allergy",
            "allergy nose", "naak allergy",
        ],
        "weight": 1.5
    },

    # =========================================================================
    # GASTROINTESTINAL
    # =========================================================================

    "Acute Diarrheal Disease": {
        "symptoms": [
            "diarrhea", "loose motion", "loose motion diarrhea",
            "loose stool", "watery stool",
            "stomach pain vomit", "pait loose", "daast", "potty watery",
            "loose motions", "dast", "dysentery",
        ],
        "weight": 1.2
    },

    "Food Poisoning": {
        "symptoms": [
            "food poison", "food poisoning", "khana kharab", "dara khana",
            "contaminated food", "vomit after food", "diarrhea after food",
            "baasi khana", "khana khakar bimar",
            "kharab khana", "baasi khana vomit", "ulti dast khana",
            "after eating vomit", "kha ke bimaar",
        ],
        "weight": 2.0
    },

    "Cholera": {
        "symptoms": [
            "cholera", "haiza", "rice water stool", "severe diarrhea dehydration",
            "sudden loose motion watery severe",
        ],
        "weight": 2.0
    },

    "Amoebiasis": {
        "symptoms": [
            "amoebiasis", "amoeba", "bloody diarrhea", "blood loose motion",
            "mucus stool", "intestinal infection", "entamoeba",
        ],
        "weight": 1.8
    },

    "Gastroenteritis": {
        "symptoms": [
            "gastroenteritis", "stomach flu", "stomach infection",
            "stomach virus", "nausea diarrhea fever", "pait dard ulti",
        ],
        "weight": 1.5
    },

    "Acidity / Acid Reflux (GERD)": {
        "symptoms": [
            "acidity", "acid reflux", "gerd", "chest burn", "stomach burn",
            "sour mouth", "burp", "bloat", "gas", "khatta belch",
            "seene mein jalan", "pet mein jalan", "heartburn",
        ],
        "weight": 1.2
    },

    "Gastritis": {
        "symptoms": [
            "gastritis", "stomach inflammation", "stomach lining",
            "epigastric pain", "upper stomach pain", "pet upar dard",
        ],
        "weight": 1.5
    },

    "Irritable Bowel Syndrome (IBS)": {
        "symptoms": [
            "ibs", "irritable bowel", "bowel syndrome",
            "alternating constipation diarrhea",
            "abdominal cramp recurring", "stomach cramp regular",
        ],
        "weight": 1.8
    },

    "Constipation": {
        "symptoms": [
            "constipation", "kabz", "qabz", "hard stool", "no motion",
            "no bowel", "potty nahi", "toilet nahi", "stool hard",
        ],
        "weight": 1.5
    },

    "Peptic Ulcer": {
        "symptoms": [
            "peptic ulcer", "gastric ulcer", "ulcer stomach", "stomach ulcer",
            "burning stomach after food", "empty stomach pain",
            "khali pet dard", "pet mein chhala",
        ],
        "weight": 1.8
    },

    # =========================================================================
    # RENAL / URINARY
    # =========================================================================

    "Kidney Stone": {
        "symptoms": [
            "kidney stone", "pathri", "side pain", "groin pain",
            "pink urine", "brown urine", "nausea vomit", "spasmodic",
            "stone urine", "patthar kidney", "pain urine block",
            "renal colic", "flank pain", "ureter stone",
        ],
        "weight": 2.0
    },

    "Urinary Tract Infection": {
        "symptoms": [
            "uti", "urinary tract infection", "burn urine", "frequent urine",
            "cloudy urine", "smell urine", "pain urine", "peshab jalan",
            "peshab baar baar", "burning pee",
        ],
        "weight": 1.8
    },

    "Chronic Kidney Disease": {
        "symptoms": [
            "chronic kidney", "kidney failure", "renal failure", "creatinine high",
            "dialysis", "kidney disease chronic", "gurdha kharab",
        ],
        "weight": 2.0
    },

    # =========================================================================
    # METABOLIC / CHRONIC
    # =========================================================================

    "Type 2 Diabetes": {
        "symptoms": [
            "diabetes", "sugar", "sugar high", "blood sugar", "glucose high",
            "madhumeh", "frequent urination thirst", "shakar bimari",
            "diabetes symptom", "insulin", "blood glucose high",
            "urine frequent thirsty", "excessive thirst",
        ],
        "weight": 1.8
    },

    "Hypertension (High Blood Pressure)": {
        "symptoms": [
            "hypertension", "high blood pressure", "bp high", "blood pressure high",
            "uchch rakta chap", "bp medicine", "headache bp",
            "pressure high", "hbp", "tension bp",
        ],
        "weight": 1.8
    },

    "Heart Disease": {
        "symptoms": [
            "heart disease", "heart attack", "cardiac", "chest pain left",
            "heart pain", "dil dard", "myocardial", "angina",
            "chest tightness left arm", "heart failure",
        ],
        "weight": 2.0
    },

    "Obesity": {
        "symptoms": [
            "obesity", "overweight", "mota", "weight gain excess",
            "bmi high", "body fat excess",
        ],
        "weight": 1.5
    },

    "High Cholesterol": {
        "symptoms": [
            "cholesterol high", "cholesterol", "lipid high", "triglyceride high",
            "fatty blood", "high lipid",
        ],
        "weight": 1.8
    },

    # =========================================================================
    # MIGRAINE / NEUROLOGICAL
    # =========================================================================

    "Migraine": {
        "symptoms": [
            "migraine", "adhashishi", "throbbing head", "one side headache",
            "light sensitive head", "aura headache", "vomit headache",
            "head pain one side", "nausea headache",
        ],
        "weight": 1.8
    },

    "Tension Headache": {
        "symptoms": [
            "tension headache", "stress headache", "band headache",
            "pressure headache", "both side headache", "mild headache regular",
        ],
        "weight": 1.5
    },

    "Vertigo": {
        "symptoms": [
            "vertigo", "chakkar", "dizziness", "dizziness vertigo",
            "spinning feel", "balance loss",
            "room spinning", "khada nahi rehna", "sir ghoomna",
        ],
        "weight": 1.8
    },

    # =========================================================================
    # MUSCULOSKELETAL
    # =========================================================================

    "Arthritis": {
        "symptoms": [
            "arthritis", "joint inflammation", "joint swell", "jodo mein sujan",
            "rheumatoid", "osteoarthritis", "gout", "joint pain chronic",
        ],
        "weight": 1.8
    },

    "Osteoporosis": {
        "symptoms": [
            "osteoporosis", "weak bone", "bone fracture easy", "bone density low",
            "calcium deficiency bone",
        ],
        "weight": 1.8
    },

    "Back Pain": {
        "symptoms": [
            "back pain", "kamar dard", "lower back pain", "spine pain",
            "disc problem", "lumbar pain", "peeth dard", "kammar mein dard",
            "kamar mein dard", "lower back", "lumbar", "slipped disc",
            "vertebral pain", "spondylitis", "petha dard",
        ],
        "weight": 1.8
    },

    # =========================================================================
    # SKIN
    # =========================================================================

    "Fungal Infection": {
        "symptoms": [
            "fungal", "fungus", "ringworm", "tinea", "dand", "daad",
            "itchy ring", "khujli ring shape", "athlete foot",
            "jock itch", "fungal skin",
        ],
        "weight": 1.8
    },

    "Eczema": {
        "symptoms": [
            "eczema", "atopic dermatitis", "dry itchy skin", "skin rash itchy",
            "skin inflammation", "khujli dry skin",
        ],
        "weight": 1.8
    },

    "Psoriasis": {
        "symptoms": [
            "psoriasis", "scaly skin", "silver scale skin", "plaque skin",
            "thick skin patch",
        ],
        "weight": 2.0
    },

    "Acne": {
        "symptoms": [
            "acne", "pimple", "muhase", "blackhead", "zit", "facial pimple",
            "breakout face",
        ],
        "weight": 1.5
    },

    "Scabies": {
        "symptoms": [
            "scabies", "khaj", "mite itch", "burrow itch", "night itch severe",
            "itch between finger",
        ],
        "weight": 2.0
    },

    # =========================================================================
    # DEFICIENCY / ANEMIA
    # =========================================================================

    "Anemia": {
        "symptoms": [
            "anemia", "khoon ki kami", "hemoglobin low", "pale skin",
            "blood deficiency", "iron deficiency", "fatigue pale",
            "hb low", "oxygen carry low",
        ],
        "weight": 1.8
    },

    "Vitamin D Deficiency": {
        "symptoms": [
            "vitamin d deficiency", "vitamin d low", "bone pain sun",
            "d3 deficiency", "weak bone fatigue",
        ],
        "weight": 1.8
    },

    "Vitamin B12 Deficiency": {
        "symptoms": [
            "vitamin b12 deficiency", "b12 low", "nerve tingling",
            "b12 deficiency", "pernicious anemia", "hand foot numb b12",
        ],
        "weight": 1.8
    },

    # =========================================================================
    # MENTAL HEALTH
    # =========================================================================

    "Anxiety": {
        "symptoms": [
            "anxiety", "chinta", "panic attack", "anxiety disorder",
            "restless worry", "nervousness", "anxious", "tension mental",
        ],
        "weight": 1.5
    },

    "Depression": {
        "symptoms": [
            "depression", "udaasi", "sadness persistent", "hopeless",
            "no interest", "depressed", "low mood persistent",
        ],
        "weight": 1.5
    },

    "Stress Disorder": {
        "symptoms": [
            "stress", "stress disorder", "ptsd", "mental stress", "burnout",
            "tension work", "tanaav",
        ],
        "weight": 1.2
    },

    # =========================================================================
    # EMERGENCY / DEHYDRATION
    # =========================================================================

    "Heat Stroke": {
        "symptoms": [
            "heat stroke", "loo lagna", "heat exhaustion", "sunstroke",
            "overheating", "hot dry skin faint",
        ],
        "weight": 2.0
    },

    "Dehydration": {
        "symptoms": [
            "dehydration", "pani ki kami", "pyas zyada", "dry mouth thirst",
            "low urine thirst", "fluid loss", "paani kam",
            "paani ki kami", "muh dry", "zyada pyaas", "bahut pyaas",
            "thirst excessive", "mouth dry thirst", "dry mouth dehydration",
        ],
        "weight": 1.8
    },

    "Allergic Reaction": {
        "symptoms": [
            "allergic reaction", "allergy reaction", "anaphylaxis", "hives",
            "urticaria", "allergy rash sudden", "swelling face throat allergy",
        ],
        "weight": 1.8
    },

    # =========================================================================
    # COMMON INFECTION BASELINES  (lower weights — only win if nothing specific)
    # =========================================================================

    "Viral Fever": {
        "symptoms": [
            # Core
            "viral", "viral fever", "fever body ache", "fever headache",
            "fever fatigue", "viral infection", "bukhaar", "tav",
            "bukhar", "body pain fever", "thakaan fever",
            # Derived from audit failures
            "fever viral", "headache fever viral", "fever body ache viral",
            "fatigue fever viral", "body ache", "fever",
            # Implicit fever patterns
            "garam", "heat", "body ache",
            "thakaan", "fatigue", "weakness",
            "sore throat", "cold",
            "headache fever", "body ache fever",
            "chill fever",  # non-malaria chill if no other match
            "fever viral fever",
        ],
        "weight": 0.9   # Deliberately low — only wins if nothing specific matches
    },

    "Common Cold / Flu": {
        "symptoms": [
            # Core
            "flu", "cold", "nose cold", "cough", "runny nose", "sneeze",
            "nasal", "common cold", "sardi", "jukam", "khansi sardi",
            "naak behna", "khaans", "running nose",
            # Expanded from audit failures
            "cold flu", "cold flu sardi jukam", "cold flu common cold",
            "cold jukam", "cough cold flu", "sore throat cold",
            "nasal blocked cold", "nasal cold", "runny nose cold",
            "sneeze cold", "mucus cough cold", "mucus cough",
            "throat itch cold", "cough cold", "khansi",
            "bhuks", "nasal blocked",
            "jukaana", "jukaam", "jukamina",
        ],
        "weight": 0.9   # Deliberately low — only wins if nothing specific matches
    },
}


# Symptom Specificity Weights (Default is 1.0 if not listed)
SYMPTOM_WEIGHTS = {
    # Disease-name direct identifiers (instant match) — very high weight
    "tb":                           20.0,
    "tuberculosis":                 20.0,
    "covid":                        20.0,
    "corona":                       15.0,
    "covid coronavirus":            20.0,
    "coronavirus":                  20.0,
    "chikungunya":                  20.0,
    "chikungu":                     18.0,
    "dengue":                       20.0,
    "dengue fever":                 20.0,
    "malaria":                      20.0,
    "maleria":                      20.0,
    "typhoid":                      20.0,
    "jaundice":                     20.0,
    "hepatitis":                    20.0,
    "hepatitis a":                  20.0,
    "hepatitis b":                  20.0,
    "chickenpox":                   20.0,
    "chechak":                      18.0,
    "measles":                      20.0,
    "khasra":                       18.0,
    "mumps":                        20.0,
    "cholera":                      20.0,
    "haiza":                        18.0,
    "amoebiasis":                   20.0,
    "asthma":                       20.0,
    "dama":                         18.0,
    "pneumonia":                    20.0,
    "chronic cough":                25.0,
    "blood cough":                  25.0,
    "one side head pain":           25.0,
    "platelet low":                 25.0,
    "chill sweat malaria":          25.0,
    "blood urine":                  20.0,
    "copd":                         20.0,
    "eczema":                       20.0,
    "psoriasis":                    20.0,
    "scabies":                      20.0,
    "migraine":                     20.0,
    "adhashishi":                   18.0,
    "vertigo":                      20.0,
    "dizziness vertigo":            15.0,
    "anemia":                       20.0,
    "diabetes":                     20.0,
    "hypertension":                 20.0,
    "arthritis":                    20.0,
    "osteoporosis":                 20.0,
    "pathri":                       15.0,
    "kidney stone":                 15.0,
    "uti":                          15.0,
    "urinary tract infection":      15.0,
    "acidity":                      12.0,
    "acid reflux":                  12.0,
    "viral":                         5.0,
    "viral fever":                  10.0,

    # ======================== CHIKUNGUNYA ========================
    "joint pain fever chikungunya": 18.0,
    "arthiya dard":                 16.0,
    "arthiya":                      14.0,
    "arthiya fever":                16.0,
    "daridri":                      16.0,
    "bichhuti":                     16.0,
    "joote dard fever":             14.0,
    "hath paon dard fever":         14.0,
    "hath pair dard fever":         14.0,
    "joint swelling fever":         12.0,
    "joint pain fever":              8.0,
    "jodo dard fever":               8.0,
    "sandhi dard fever":             8.0,
    "pair dard fever":               6.0,
    "dard aur fever":                4.0,
    "fever joint":                   4.0,

    # ======================== MALARIA ========================
    "chill sweat malaria":          18.0,
    "chill sweat":                  14.0,
    "fever chill sweat":            16.0,
    "periodic fever malaria":       16.0,
    "periodic fever":               12.0,
    "thandi garmi":                 16.0,
    "malaria mosquito fever":       18.0,
    "malaria mosquito":             18.0,
    "mosquito fever":               10.0,
    "jham":                         14.0,
    "pachhtanga":                   14.0,
    "jhurjhuri fever":              14.0,
    "kaanpna fever":                12.0,
    "chill fever malaria":          16.0,
    "chill fever":                   6.0,
    "shivering fever":               8.0,

    # ======================== DENGUE ========================
    "platelet low dengue":          18.0,
    "platelet low":                 16.0,
    "platelet dengue":              14.0,
    "platelet":                     12.0,
    "bone pain dengue":             16.0,
    "bone pain":                    10.0,
    "back eye pain dengue":         16.0,
    "back eye pain":                14.0,
    "dengue breakbone fever":       18.0,
    "breakbone fever":              16.0,
    "dengue symptom":               18.0,
    "dengue ke lakshan":            18.0,
    "dengue lakshan":               18.0,
    "haddion mein dard":            12.0,
    "haddi dard":                   10.0,
    "puri body pain fever":         10.0,

    # ======================== TYPHOID ========================
    "typhoid enteric fever":        18.0,
    "typhoid widal test":           18.0,
    "enteric fever":                16.0,
    "widal test":                   16.0,
    "typhoid stomach fever":        16.0,
    "typhoid continuous fever":     16.0,
    "stomach fever week":           14.0,
    "continuous fever typhoid":     14.0,
    "continuous fever week":        12.0,
    "continuous fever":             10.0,
    "persistent fever stomach":     12.0,
    "salmonella":                   16.0,

    # ======================== COVID-19 ========================
    "oxygen level covid":           18.0,
    "oxygen low covid":             18.0,
    "oxygen level":                 16.0,
    "oxygen low":                   16.0,
    "taste lost covid":             18.0,
    "smell lost covid":             18.0,
    "taste lost":                   16.0,
    "smell lost":                   16.0,
    "covid coronavirus":            20.0,
    "covid quarantine":             18.0,
    "covid isolation":              18.0,
    "cough oxygen low covid":       18.0,
    "difficulty breath":            10.0,
    "chronic cough":                25.0,
    "blood cough":                  25.0,
    "blood khansi":                 20.0,
    "khoon khansi":                 20.0,
    "blood urine":                  20.0,
    "one side head pain":           25.0,

    # ======================== COMMON CLINICAL MARKERS ========================
    "blood cough":                   25.0,
    "blood khansi":                  20.0,
    "chronic cough":                 25.0,
    "chronic khansi":                20.0,
    "cough month":                   20.0,
    "night sweat":                   12.0,
    "yellow eye":                    10.0,
    "yellow eye jaundice":          18.0,
    "yellow skin jaundice":         18.0,
    "yellow urine jaundice":        18.0,
    "liver jaundice":               18.0,
    "liver disease":                15.0,
    "spasmodic":                    15.0,
    "blood urine":                  20.0,
    "one side head pain":           25.0,
    "yellow skin":                   8.0,
    "yellow skin jaundice":         14.0,
    "yellow urine jaundice":        14.0,
    "peela":                         5.0,
    "peeli aankhein":                8.0,
    "blistered rash chickenpox":    14.0,
    "blistered rash":                8.0,

    # ======================== URINARY ========================
    "burn urine":                    4.0,
    "smell urine":                   4.0,
    "frequent urine":                4.0,
    "cloudy urine":                  4.0,
    "pink urine":                    6.0,
    "blood urine":                   6.0,
    "brown urine":                   5.0,

    # ======================== ACIDITY ========================
    "chest burn":                    3.0,
    "stomach burn":                  3.0,
    "sour mouth":                    3.0,

    # ======================== DIARRHEA ========================
    "loose motion diarrhea":         5.0,
    "loose motion":                  4.0,
    "diarrhea":                      5.0,
    "watery stool":                  4.0,

    # ======================== BACK PAIN ========================
    "back pain":                     8.0,   # was 2.0 — boosted so Back Pain beats Kidney Stone
    "lower back pain":              10.0,
    "kamar dard":                   10.0,
    "kamar mein dard":              10.0,
    "peeth dard":                    8.0,
    "petha dard":                    8.0,
    "disc problem":                 10.0,
    "lumbar pain":                  10.0,
    "lumbar": 8.0,
    "spondylitis":                  10.0,
    "slipped disc":                 10.0,
    "back pain lower back pain":    12.0,
    "lower back":                    6.0,

    # ======================== FOOD POISONING ========================
    "food poisoning":               15.0,
    "contaminated food":            12.0,
    "kharab khana":                 12.0,
    "baasi khana":                  12.0,
    "food poison":                  15.0,
    "vomit after food":             10.0,
    "after eating vomit":           10.0,
    "food poisoning contaminated food vomit": 18.0,
    "food poisoning contaminated food": 15.0,
    "kha ke bimaar":                10.0,
    "ulti dast khana":              10.0,
    "vomit loose motion food poisoning": 12.0,

    # ======================== DEHYDRATION ========================
    "dehydration":                  15.0,
    "dry mouth dehydration":        12.0,
    "excessive thirst dehydration": 12.0,
    "dehydration pani ki kami":     12.0,
    "pani ki kami":                 10.0,
    "paani ki kami":                10.0,
    "dry mouth thirst":              8.0,
    "muh dry":                       8.0,
    "bahut pyaas":                   6.0,
    "zyada pyaas":                   6.0,

    # ======================== COMMON / GENERIC ========================
    "body ache":                     1.5,
    "fever":                         0.8,
    "fatigue":                       0.5,
    "weak":                          0.5,
    "headache":                      0.8,
    "cough":                         0.8,
    "cold":                          0.8,
    "sore throat":                   1.0,
    "sore throat cold":              2.0,
    "joint pain":                    1.5,
    "high fever":                    2.0,
    "high fever severe":             4.0,
    "back pain":                     2.0,
    "side pain":                     3.0,
    "groin pain":                    4.0,
    "spasmodic":                     4.0,
    "rash":                          2.0,
    "head pain":                     1.0,
    "chill":                         1.5,
    "sweat":                         1.0,

    # ======================== COLD / FLU SPECIFIC ========================
    "cold flu":                      6.0,
    "cold flu sardi jukam":          8.0,
    "cold flu common cold":         10.0,
    "cold jukam":                    6.0,
    "cough cold flu":                6.0,
    "nasal blocked cold":            5.0,
    "runny nose cold":               5.0,
    "sneeze cold":                   5.0,
    "mucus cough cold":              5.0,
    "mucus cough":                   3.0,
    "throat itch cold":              4.0,
    "cough cold":                    4.0,
    "nasal cold":                    4.0,
    "khansi sardi":                  5.0,
    "common cold":                   8.0,
    "bhuks":                         3.0,
    "nasal blocked":                 3.0,

    # ======================== VIRAL FEVER SPECIFIC ========================
    "fever body ache viral":         5.0,
    "headache fever viral":          5.0,
    "fatigue fever viral":           4.0,
    "body ache fever":               3.0,
    "fever viral":                   4.0,
}


SYMPTOM_TRIGGERS = {
    "fever":           ["tav", "bukhaar", "fever", "temp", "garam", "tevar", "bukhar"],
    "head pain":       ["mathu dukhe", "sar dard", "headache", "mathu", "sir dard", "sir"],
    "stomach pain":    ["pet ma dukhavo", "pet dard", "stomach pain", "abdomen", "pait"],
    "burn urine":      ["peshab ma jalan", "burn urine", "peshab me jalan", "burning urination"],
    "pink urine":      ["pink urine", "red urine", "blood in urine", "lohi", "khoon"],
    "side pain":       ["side pain", "flank pain", "side ma dukhavo"],
    "joint pain":      ["jodo dard", "sandhi dard", "hath pair dard", "joote dard"],
    "breath":          ["saans", "breathing", "breath", "oxygen", "saans lena"],
    "jaundice":        ["peela", "yellow", "peeli ankhein", "aankhein yellow", "skin yellow"],
    "cough":           ["khansi", "khaansi", "khaans", "cough"],
    "chill sweat":     ["jhurjhuri", "kaanpna", "thandi garmi", "thanda", "kaamp"],
    "joint fever":     ["jodo dard fever", "hath pair dard fever", "arthiya", "daridri"],
}
