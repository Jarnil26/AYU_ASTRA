import joblib
import re
import torch
from sklearn.base import BaseEstimator, TransformerMixin
from common_diseases import COMMON_DISEASES, SYMPTOM_TRIGGERS, SYMPTOM_WEIGHTS
from astra_models import MedicalTextNormalizer
from astra_embeddings import AstraEmbeddingEngine

# ---------------------------------------------------------------------------
# Tier-0: Direct Disease-Name Detection Map
# If the user literally says "dengue", "tb", "typhoid", etc. we catch it here.
# ---------------------------------------------------------------------------
DIRECT_DISEASE_KEYWORDS = {
    # The key is a substring to look for in the ORIGINAL (raw) lowercased input.
    # The value is the canonical disease name in COMMON_DISEASES.
    "tuberculosis":     "Tuberculosis (TB)",
    " tb ":             "Tuberculosis (TB)",
    "tb symptom":       "Tuberculosis (TB)",
    "tb treatment":     "Tuberculosis (TB)",
    "tb test":          "Tuberculosis (TB)",
    "tb ka":            "Tuberculosis (TB)",
    "tb hai":           "Tuberculosis (TB)",
    "tb ke":            "Tuberculosis (TB)",
    "tb se":            "Tuberculosis (TB)",
    "tb mein":          "Tuberculosis (TB)",
    "lung tb":          "Tuberculosis (TB)",

    "covid":            "COVID-19",
    "corona":           "COVID-19",
    "coronavirus":      "COVID-19",
    "covid-19":         "COVID-19",
    "covid19":          "COVID-19",

    "dengue":           "Dengue Fever",

    "chikungunya":      "Chikungunya",
    "chikungu":         "Chikungunya",
    "chikunagunya":     "Chikungunya",
    "chikin gunyu":     "Chikungunya",
    "chikin":           "Chikungunya",  # "chikin gunyu ka lihaav"
    "daridri":          "Chikungunya",  # Gujarati joint-pain term
    "bichhuti":         "Chikungunya",
    "arthiya":          "Chikungunya",  # "arthiya dard" = joint pain

    "malaria":          "Malaria",
    "maleria":          "Malaria",
    "pachhtanga":       "Malaria",
    "jham":             "Malaria",

    "typhoid":          "Typhoid",
    "enteric fever":    "Typhoid",
    "widal test":       "Typhoid",

    "jaundice":         "Jaundice",
    "peeli aankhein":   "Jaundice",
    "peela chehra":     "Jaundice",
    "peela peshab":     "Jaundice",
    "skin yellow":      "Jaundice",
    "aankhein yellow":  "Jaundice",
    "yellow eye":       "Jaundice",
    "yellow skin":      "Jaundice",

    "hepatitis a":      "Hepatitis A",
    "hepatitis b":      "Hepatitis B",
    "hepatitis":        "Hepatitis A",  # fallback

    "chickenpox":       "Chickenpox",
    "chechak":          "Chickenpox",
    "chhoti matha":     "Chickenpox",
    "chhoti mata":      "Chickenpox",
    "varicella":        "Chickenpox",

    "measles":          "Measles",
    "khasra":           "Measles",
    "khasara":          "Measles",
    "rubeola":          "Measles",

    "mumps":            "Mumps",
    "gugan":            "Mumps",

    "cholera":          "Cholera",
    "haiza":            "Cholera",

    "amoebiasis":       "Amoebiasis",
    "amoeba":           "Amoebiasis",

    "pneumonia":        "Pneumonia",
    "nimoniya":         "Pneumonia",

    "asthma":           "Asthma",
    "dama":             "Asthma",

    "bronchitis":       "Bronchitis",

    "copd":             "Chronic Obstructive Pulmonary Disease (COPD)",

    "migraine":         "Migraine",
    "adhashishi":       "Migraine",

    "vertigo":          "Vertigo",

    "diabetes":         "Type 2 Diabetes",
    "madhumeh":         "Type 2 Diabetes",

    "hypertension":     "Hypertension (High Blood Pressure)",

    "arthritis":        "Arthritis",
    "rheumatoid":       "Arthritis",

    "psoriasis":        "Psoriasis",

    "eczema":           "Eczema",

    "scabies":          "Scabies",

    "anemia":           "Anemia",
    "anaemia":          "Anemia",

    "kidney stone":     "Kidney Stone",
    "pathri":           "Kidney Stone",

    "urinary tract infection": "Urinary Tract Infection",
    "uti":              "Urinary Tract Infection",

    "acidity":          "Acidity / Acid Reflux (GERD)",
    "acid reflux":      "Acidity / Acid Reflux (GERD)",
    "gerd":             "Acidity / Acid Reflux (GERD)",

    "cholesterol":      "High Cholesterol",

    "ibs":              "Irritable Bowel Syndrome (IBS)",
    "irritable bowel":  "Irritable Bowel Syndrome (IBS)",

    "constipation":     "Constipation",
    "kabz":             "Constipation",
    "qabz":             "Constipation",

    "food poisoning":   "Food Poisoning",
    "food poison":      "Food Poisoning",

    "gastritis":        "Gastritis",
    "gastroenteritis":  "Gastroenteritis",

    "peptic ulcer":     "Peptic Ulcer",
    "gastric ulcer":    "Peptic Ulcer",

    "heat stroke":      "Heat Stroke",
    "loo lagna":        "Heat Stroke",
    "sunstroke":        "Heat Stroke",

    "dehydration":      "Dehydration",

    "anxiety":          "Anxiety",
    "panic attack":     "Anxiety",

    "depression":       "Depression",

    "allergic rhinitis": "Allergic Rhinitis",

    "vitamin d deficiency": "Vitamin D Deficiency",
    "vitamin b12":       "Vitamin B12 Deficiency",

    "osteoporosis":     "Osteoporosis",

    "chronic kidney":   "Chronic Kidney Disease",
    "kidney failure":   "Chronic Kidney Disease",
    "renal failure":    "Chronic Kidney Disease",

    "obesity":          "Obesity",
    "lung infection":   "Pneumonia",
    "fungal":           "Fungal Infection",
    "ringworm":         "Fungal Infection",
    "tinea":            "Fungal Infection",
    "heart disease":    "Heart Disease",
    "heart attack":     "Heart Disease",

    # Food Poisoning explicit phrases
    "food poisoning":   "Food Poisoning",
    "food poison":      "Food Poisoning",
    "kharab khana":     "Food Poisoning",
    "baasi khana":      "Food Poisoning",
    "khana kharab":     "Food Poisoning",

    # Dehydration explicit phrases
    "dehydration":      "Dehydration",
    "pani ki kami":     "Dehydration",
    "paani ki kami":    "Dehydration",
    "muh dry":          "Dehydration",

    # Common cold explicit phrases
    "common cold":      "Common Cold / Flu",
    "common flu":       "Common Cold / Flu",
    "flu hai":          "Common Cold / Flu",
    "jukam hai":        "Common Cold / Flu",
    "jukam ho":         "Common Cold / Flu",

    # Dengue-specific
    "platelet low":     "Dengue Fever",
    "platelet": "Dengue Fever",
    "dengue lakshan":   "Dengue Fever",
    "dengue ke lakshan": "Dengue Fever",
    "dengue symptom":   "Dengue Fever",

    # Malaria-specific chill-sweat pattern
    "thandi garmi":     "Malaria",
    "thandi aur garmi": "Malaria",
    "chill sweat":      "Malaria",
    "jhurjhuri":        "Malaria",

    # Typhoid-specific
    "widal":            "Typhoid",
    "salmonella":       "Typhoid",
}


# ---------------------------------------------------------------------------
# Tier-0B: Symptom-Based Pattern Rules
# Clinical pattern combinations that identify specific diseases
# regardless of whether the disease name is mentioned.
# ---------------------------------------------------------------------------
CLINICAL_PATTERNS = [
    # (disease_name, required_keywords, excluded_keywords, min_matches)
    # Required: all tokens in required_keywords must appear in normalized text
    # Excluded: if any of these appear, skip this rule
    # min_matches: how many from required must match

    # MALARIA: chills + fever (without COVID keywords)
    {
        "disease": "Malaria",
        "required": ["chill", "fever"],
        "any_of": ["chill sweat", "chill fever", "periodic fever", "jhurjhuri", "kaanpna", "thanda", "thandak"],
        "excluded": ["dengue", "covid", "chikungunya", "typhoid"],
        "min_any": 1,
        "score": 8.0,
    },

    # CHIKUNGUNYA: joint pain + fever (without platelet/dengue)
    {
        "disease": "Chikungunya",
        "required": ["fever"],
        "any_of": ["joint pain", "joint", "jodo", "sandhi", "arthiya", "daridri"],
        "excluded": ["platelet", "dengue", "covid", "malaria"],
        "min_any": 1,
        "score": 8.0,
    },

    # DENGUE: high fever + body ache + NO specific cold/flu symptoms
    {
        "disease": "Dengue Fever",
        "required": ["fever"],
        "any_of": ["bone pain", "platelet", "rash", "back eye pain", "haddi", "haddion", "breakbone"],
        "excluded": ["covid", "malaria", "typhoid"],
        "min_any": 1,
        "score": 10.0,
    },

    # TYPHOID: continuous fever + stomach/digestive symptoms
    {
        "disease": "Typhoid",
        "required": ["fever"],
        "any_of": ["stomach", "continuous", "persistent", "week", "pet", "widal", "salmonella"],
        "excluded": ["dengue", "covid", "malaria", "chikungunya"],
        "min_any": 1,
        "score": 8.5,
    },

    # COVID-19: breathing difficulty / oxygen issues / taste-smell loss
    {
        "disease": "COVID-19",
        "required": [],
        "any_of": ["oxygen", "taste lost", "smell lost", "difficulty breath", "covid", "corona"],
        "excluded": ["malaria", "dengue", "typhoid", "chikungunya"],
        "min_any": 1,
        "score": 12.0,
    },

    # COMMON COLD: cold/sneezing/runny nose without fever dominance
    {
        "disease": "Common Cold / Flu",
        "required": [],
        "any_of": ["cold", "sneeze", "runny nose", "nasal blocked", "sardi", "jukam",
                   "bhuks", "nasal", "mucus cough", "sore throat cold"],
        "excluded": ["dengue", "covid", "malaria", "typhoid", "chikungunya"],
        "min_any": 1,
        "score": 5.0,
    },

    # VIRAL FEVER: any fever/heat/bukhaar indicator without specific disease markers
    {
        "disease": "Viral Fever",
        "required": [],
        "any_of": ["fever", "heat", "viral fever", "body ache", "headache", "fatigue",
                   "bukhaar", "tav", "bukhar", "high fever", "viral"],
        "excluded": ["dengue", "covid", "malaria", "typhoid", "chikungunya", "platelet",
                     "oxygen", "taste lost", "smell lost", "joint pain fever",
                     "cold flu", "jukam", "sardi", "nasal", "sneeze"],
        "min_any": 1,
        "score": 4.0,
    },

    # FOOD POISONING: vomiting/diarrhea after eating
    {
        "disease": "Food Poisoning",
        "required": [],
        "any_of": ["contaminated food", "food poisoning", "vomit", "kharab", "baasi"],
        "excluded": ["dengue", "covid", "malaria", "typhoid"],
        "min_any": 2,
        "score": 8.0,
    },

    # DEHYDRATION: dry mouth + thirst or explicit dehydration
    {
        "disease": "Dehydration",
        "required": [],
        "any_of": ["thirst", "dry mouth", "excessive thirst", "dehydration", "pani ki kami",
                   "fluid loss", "dry mouth dehydration"],
        "excluded": ["dengue", "covid", "malaria", "diabetes", "cholera"],
        "min_any": 1,
        "score": 6.0,
    },

    # CHOLERA: Severe Watery Diarrhea / Haiza
    {
        "disease": "Cholera",
        "required": [],
        "any_of": ["cholera", "haiza", "rice water", "watery diarrhea", "watery loose motion"],
        "excluded": [],
        "min_any": 1,
        "score": 12.0,
    },

    # HEPATITIS A: Liver disease + Jaundice/Yellow
    {
        "disease": "Hepatitis A",
        "required": ["liver"],
        "any_of": ["jaundice", "yellow", "liver disease", "liver problem", "liver swelling", "hepatitis"],
        "excluded": [],
        "min_any": 1,
        "score": 11.0, 
    },

    # HEAT STROKE: Heat + Dizziness/Faint/Loo
    {
        "disease": "Heat Stroke",
        "required": ["heat"],
        "any_of": ["dizziness", "faint", "vertigo", "heat stroke"],
        "excluded": [],
        "min_any": 1,
        "score": 10.0,
    },
    # TUBERCULOSIS Path: Chronic cough OR Blood cough + Weight loss/Night sweat
    {
        "disease": "Tuberculosis (TB)",
        "required": [],
        "any_of": ["blood cough", "chronic cough", "blood spit", "chronic khansi"],
        "min_any": 1,
        "bonus_if": ["weight loss", "night sweat", "fever"],
        "score": 15.0,
    },
    # MIGRAINE Path: One side head pain + Nausea
    {
        "disease": "Migraine",
        "required": ["one side head pain"],
        "any_of": ["vomit", "nausea", "light sensitive"],
        "min_any": 0, # Required is enough
        "score": 12.0,
    },
    # MALARIA Path: Chill + Sweat (Classic periodic)
    {
        "disease": "Malaria",
        "required": ["chill", "sweat"],
        "any_of": ["fever", "periodic fever"],
        "min_any": 0,
        "score": 15.0,
    },
]

class AstraAssistant:
    def __init__(self, model_path, encoder_path, kb_path):
        print("Initializing Astra AI Assistant v5.0 (Dynamic Re-healing)...")
        self.pipeline = joblib.load(model_path)
        self.le = joblib.load(encoder_path)
        self.kb = joblib.load(kb_path)
        self.norm = MedicalTextNormalizer()
        
        # ------------------------------------------------------------------
        # DYNAMIC RE-HEAL: Normalize Knowledge Base at Runtime
        # This ensures symptom lists match normalized input tokens perfectly.
        # ------------------------------------------------------------------
        from common_diseases import COMMON_DISEASES as CD, SYMPTOM_WEIGHTS as SW
        
        self.common_diseases = {}
        for disease, info in CD.items():
            norm_symptoms = [self.norm.normalize(s) for s in info["symptoms"]]
            
            # Phase 2: Negative Weights parsing
            negative_symptoms = {}
            if "negative_symptoms" in info:
                for neg_s, penalty in info["negative_symptoms"].items():
                    negative_symptoms[self.norm.normalize(neg_s)] = penalty

            self.common_diseases[disease] = {
                "symptoms": norm_symptoms,
                "weight": info["weight"],
                "negative_symptoms": negative_symptoms
            }
            
        self.symptom_weights = {}
        for s, w in SW.items():
            norm_s = self.norm.normalize(s)
            self.symptom_weights[norm_s] = max(w, self.symptom_weights.get(norm_s, 0))

        # ------------------------------------------------------------------
        # V6.0: Local Semantic Search Engine (No API Key required)
        # Load precomputed embeddings or build them if missing.
        # ------------------------------------------------------------------
        self.emb_engine = AstraEmbeddingEngine()
        if not self.emb_engine.load_index():
            # Use the normalized diseases for indexing
            self.emb_engine.build_index(self.common_diseases)

    def get_response(self, user_input):
        raw_lower = user_input.lower()
        normalized_input = self.norm.normalize(user_input)
        input_tokens = set(normalized_input.split())

        # ------------------------------------------------------------------
        # Step 1: Handle Greetings / Identity (only for very short inputs)
        # ------------------------------------------------------------------
        is_greeting = any(w in input_tokens for w in ["hi", "hello", "namaste", "khem", "cho", "hey"])
        if is_greeting and len(input_tokens) < 3:
            return "Namaste! (નમસ્તે!) I am Astra, your Medical AI Assistant. Please describe your symptoms."

        if any(w in input_tokens for w in ["who", "identity", "tame", "kon"]):
            return "I am Astra, specialized in Indian Medical Diagnosis and Ayurvedic remedies."

        # ------------------------------------------------------------------
        # Tier 0: Direct Disease-Name Detection
        # If user mentions a disease name explicitly, match it instantly.
        # ------------------------------------------------------------------
        tier0_match = None
        tier0_score = 0
        for keyword, disease_name in DIRECT_DISEASE_KEYWORDS.items():
            if keyword in raw_lower:
                # Give preference to longer, more specific matches
                if len(keyword) > tier0_score:
                    tier0_match = disease_name
                    tier0_score = len(keyword)

        # ------------------------------------------------------------------
        # Tier 1: Heuristic Specificity-Weighted Matching
        # ------------------------------------------------------------------
        common_matches = []
        for disease, info in self.common_diseases.items():
            symptoms = info["symptoms"]
            d_weight = info["weight"]

            score = 0.0
            matches = 0

            for s in symptoms:
                # Check against the concatenated normalized text (for phrase matching)
                if s in normalized_input:
                    s_weight = self.symptom_weights.get(s, 1.0)
                    score += s_weight
                    matches += 1
                else:
                    # Fallback: all words of symptom present in tokens
                    s_words = s.split()
                    if len(s_words) > 1 and all(w in input_tokens for w in s_words):
                        s_weight = self.symptom_weights.get(s, 1.0)
                        score += s_weight
                        matches += 1

            # Phase 2: Apply Penalties
            for neg_s, penalty in info.get("negative_symptoms", {}).items():
                if neg_s in normalized_input:
                    score += penalty  # Penalty should be negative (e.g. -10.0)

            if matches > 0:
                final_score = score * d_weight
                common_matches.append((disease, final_score, matches))

        # Sort by specificity score descending
        common_matches.sort(key=lambda x: (x[1], x[2]), reverse=True)

        # ------------------------------------------------------------------
        # Tier 1B: Clinical Pattern Matching
        # Apply symptom-combination rules for diseases without explicit names
        # ------------------------------------------------------------------
        pattern_matches = []
        for pattern in CLINICAL_PATTERNS:
            disease = pattern["disease"]

            # Check excluded keywords — if any present, skip this pattern
            excluded_hit = any(ex in normalized_input for ex in pattern.get("excluded", []))
            if excluded_hit:
                continue

            # Check required keywords — ALL must be present
            required_all_present = all(req in normalized_input for req in pattern.get("required", []))
            if not required_all_present:
                continue

            # Check any_of — at least min_any must be present
            any_of = pattern.get("any_of", [])
            min_any = pattern.get("min_any", 1)
            any_count = sum(1 for kw in any_of if kw in normalized_input)
            if any_count >= min_any:
                pattern_matches.append((disease, pattern["score"], any_count))

        # Sort pattern matches by score
        pattern_matches.sort(key=lambda x: (x[1], x[2]), reverse=True)

        # ------------------------------------------------------------------
        # Tier-1C: Semantic Retrieval (Local AI Understanding)
        # Use embeddings to find matches when keywords are insufficient.
        # ------------------------------------------------------------------
        semantic_matches = []
        # Only trigger if we don't have a high-confidence direct or heuristic hit
        if not tier0_match and (not common_matches or common_matches[0][1] < 10.0):
            # The embedding engine understands 'burning stomach' as 'acidity'
            hits = self.emb_engine.search(user_input, top_k=2, assistant_norm=self.norm)
            for h in hits:
                semantic_matches.append((h['disease'], h['score']))

        # ------------------------------------------------------------------
        # Tier 2: ML Prediction
        # ------------------------------------------------------------------
        try:
            probs = self.pipeline.predict_proba([user_input])[0]
            top_idx = probs.argsort()[-3:][::-1]
            ml_preds = [(self.le.inverse_transform([idx])[0], probs[idx]) for idx in top_idx]
        except Exception:
            ml_preds = []

        # ------------------------------------------------------------------
        # Hybrid Logic: Merge Tier-0, Tier-1, Tier-1B, Tier-2
        # Priority: Tier-0 > Tier-1 (if high score) > Tier-1B > Tier-2
        # ------------------------------------------------------------------
        final_preds = []
        seen = set()

        # Tier-0: Direct name match always wins
        if tier0_match:
            final_preds.append((tier0_match, 0.99))
            seen.add(tier0_match.lower())

        # Tier-1: High-confidence heuristic matches
        for disease, score, m_count in common_matches[:3]:
            if disease.lower() not in seen:
                # Threshold: 0.7 so even single symptoms like 'cough' or 'fever' get through
                if score >= 0.7:
                    conf = 0.98 if score >= 10.0 else (0.92 if score >= 5.0 else 0.85)
                    final_preds.append((disease, conf))
                    seen.add(disease.lower())

        # Tier-1B: Clinical pattern matching (fills gaps where no direct name)
        for disease, score, any_count in pattern_matches[:2]:
            if disease.lower() not in seen:
                conf = 0.88 if score >= 8.0 else 0.80
                final_preds.append((disease, conf))
                seen.add(disease.lower())

        # Tier-1C: Semantic Local-Gen AI
        for disease, s_score in semantic_matches:
            if disease.lower() not in seen:
                # Threshold for semantic match: 0.55 for MiniLM is usually solid
                if s_score >= 0.55:
                    conf = 0.90 if s_score >= 0.75 else 0.82
                    final_preds.append((disease, conf))
                    seen.add(disease.lower())

        # Tier-2: ML predictions (with relaxed gatekeeper)
        for disease, conf in ml_preds:
            if disease.lower() not in seen:
                is_rare = disease not in COMMON_DISEASES
                # Relaxed gatekeeper: only block if BOTH rare AND very low confidence
                if is_rare and conf < 0.65 and not common_matches and not tier0_match:
                    continue
                final_preds.append((disease, conf))
                seen.add(disease.lower())

        # ------------------------------------------------------------------
        # No Prediction
        # ------------------------------------------------------------------
        if not final_preds:
            return self._generate_unknown_response(input_tokens)

        # ------------------------------------------------------------------
        # Format Response
        # ------------------------------------------------------------------
        top_disease, top_conf = final_preds[0]
        priority_label = "Common Condition" if top_disease in COMMON_DISEASES else f"{top_conf*100:.1f}%"
        response = f"\n🎯 **Possible Condition:** {top_disease} (Priority: {priority_label})\n"

        # Knowledge Base: Ayurveda
        disease_info = self.kb["disease_to_ayurveda"].get(top_disease.lower())
        if not disease_info:
            # Try common fallbacks
            for fallback_key in [top_disease.split("(")[0].strip().lower(), "viral fever"]:
                disease_info = self.kb["disease_to_ayurveda"].get(fallback_key)
                if disease_info:
                    break

        if disease_info:
            response += "\n🌿 **Ayurvedic Remedies (આयुर्वेदिक ઉپचার):**\n"
            for r in disease_info.get("remedies", [])[:3]:
                response += f"- {r}\n"
            response += "\n🥗 **Diet & Lifestyle (ખોરાક અने जीवनशैली):**\n"
            for d in disease_info.get("diet", [])[:2]:
                response += f"- Diet: {d}\n"
            for l in disease_info.get("lifestyle", [])[:2]:
                response += f"- Lifestyle: {l}\n"

        if len(final_preds) > 1:
            response += "\n📋 **Other possibilities:** " + ", ".join([p[0] for p in final_preds[1:3]]) + "\n"

        response += "\n---\n*Disclaimer: This is an AI tool for informational purposes only. Consult a doctor for professional advice.*"
        return response

    def _generate_unknown_response(self, input_tokens):
        response = "\n⚠️ **No Clear Condition Identified**\n"
        response += "I couldn't match your description to a specific common condition with high confidence.\n"
        response += "\n📋 **Suggested Follow-up Questions:**\n"

        found_questions = False
        for word in input_tokens:
            if word in self.kb["symptom_to_followup"]:
                questions = self.kb["symptom_to_followup"][word]
                for q in questions[:3]:
                    response += f"- {q}\n"
                found_questions = True
                break

        if not found_questions:
            response += "- How long have you been feeling this way?\n"
            response += "- Do you have any other symptoms like fever or pain?\n"
            response += "- Is the pain sharp or dull?\n"

        response += "\n---\n*Disclaimer: Please consult a doctor if symptoms persist or worsen.*"
        return response


def main():
    import os
    base_path = os.path.dirname(os.path.abspath(__file__))
    m_path = os.path.join(base_path, "astra_model_advanced.pkl")
    e_path = os.path.join(base_path, "label_encoder.pkl")
    k_path = os.path.join(base_path, "astra_kb.joblib")

    if not all(os.path.exists(p) for p in [m_path, e_path, k_path]):
        print(f"System Error: Model files missing at {base_path}")
        return

    assistant = AstraAssistant(m_path, e_path, k_path)
    print("\n------------------------------------------------")
    print("Welcome to Astra Medical AI v4.0")
    print("Type 'exit' to stop.")
    print("------------------------------------------------")

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("Astra: Dhanyavad! (ধন্যবাদ!) Stay healthy!")
            break
        response = assistant.get_response(user_input)
        print(f"\nAstra: {response}")


if __name__ == "__main__":
    main()
