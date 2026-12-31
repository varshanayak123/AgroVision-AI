"""Guidance text. Disease symptoms are English; general advice is translated."""

# PlantVillage folder name: (crop, disease, type, symptoms)
CLASSES = {
    "Apple___Apple_scab": ("Apple", "Apple Scab", "fungal", "Olive-green to black velvety spots on leaves and fruit."),
    "Apple___Black_rot": ("Apple", "Black Rot", "fungal", "Purple-edged leaf spots with tan centres; rotting fruit."),
    "Apple___Cedar_apple_rust": ("Apple", "Cedar Apple Rust", "fungal", "Bright yellow-orange spots on leaves."),
    "Apple___healthy": ("Apple", "Healthy", "healthy", ""),
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": ("Corn", "Gray Leaf Spot", "fungal", "Long rectangular grey-tan lesions between veins."),
    "Corn_(maize)___Common_rust_": ("Corn", "Common Rust", "fungal", "Reddish-brown powdery pustules on both leaf surfaces."),
    "Corn_(maize)___Northern_Leaf_Blight": ("Corn", "Northern Leaf Blight", "fungal", "Long cigar-shaped grey-green lesions."),
    "Corn_(maize)___healthy": ("Corn", "Healthy", "healthy", ""),
    "Grape___Black_rot": ("Grape", "Black Rot", "fungal", "Brown spots with dark borders; shrivelled black berries."),
    "Grape___Esca_(Black_Measles)": ("Grape", "Esca (Black Measles)", "fungal", "Tiger-stripe discoloration between veins; spotted berries."),
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": ("Grape", "Leaf Blight", "fungal", "Irregular dark brown spots that merge."),
    "Grape___healthy": ("Grape", "Healthy", "healthy", ""),
    "Potato___Early_blight": ("Potato", "Early Blight", "fungal", "Brown spots with concentric rings on older leaves."),
    "Potato___Late_blight": ("Potato", "Late Blight", "blight", "Dark water-soaked patches, white growth underneath in humid weather."),
    "Potato___healthy": ("Potato", "Healthy", "healthy", ""),
    "Tomato___Bacterial_spot": ("Tomato", "Bacterial Spot", "bacterial", "Small dark water-soaked spots, often with yellow halos."),
    "Tomato___Early_blight": ("Tomato", "Early Blight", "fungal", "Target-like rings in brown spots on lower leaves."),
    "Tomato___Late_blight": ("Tomato", "Late Blight", "blight", "Large greasy grey-green patches that turn brown quickly."),
    "Tomato___Leaf_Mold": ("Tomato", "Leaf Mold", "fungal", "Yellow patches above, olive-brown mould below."),
    "Tomato___Septoria_leaf_spot": ("Tomato", "Septoria Leaf Spot", "fungal", "Many small round spots with grey centres."),
    "Tomato___Spider_mites Two-spotted_spider_mite": ("Tomato", "Spider Mites", "mite", "Fine yellow speckling and webbing under leaves."),
    "Tomato___Target_Spot": ("Tomato", "Target Spot", "fungal", "Brown lesions with faint concentric rings."),
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": ("Tomato", "Yellow Leaf Curl Virus", "viral", "Upward-curled yellow leaves and stunted plants."),
    "Tomato___Tomato_mosaic_virus": ("Tomato", "Mosaic Virus", "viral", "Mottled light and dark green, distorted leaves."),
    "Tomato___healthy": ("Tomato", "Healthy", "healthy", ""),
}

# type: {lang: (prevention, next steps)}
ADVICE = {
    "fungal": {
        "en": ("Remove infected debris, rotate crops, keep leaves dry and improve airflow.", "Isolate affected leaves and ask a local expert about a suitable fungicide."),
        "hi": ("संक्रमित अवशेष हटाएँ, फसल चक्र अपनाएँ, पत्तियाँ सूखी रखें और हवा का बहाव बढ़ाएँ।", "प्रभावित पत्तियाँ अलग करें और उचित फफूंदनाशक के लिए विशेषज्ञ से पूछें।"),
        "mr": ("बाधित अवशेष काढा, पीक फेरपालट करा, पाने कोरडी ठेवा आणि हवा खेळती ठेवा.", "बाधित पाने वेगळी करा आणि योग्य बुरशीनाशकासाठी तज्ज्ञांचा सल्ला घ्या."),
    },
    "blight": {
        "en": ("Use healthy seed, avoid overhead watering and destroy infected plants.", "This spreads fast. Contact an agricultural officer today."),
        "hi": ("स्वस्थ बीज लें, ऊपर से सिंचाई न करें और संक्रमित पौधे नष्ट करें।", "यह तेज़ी से फैलता है। आज ही कृषि अधिकारी से संपर्क करें।"),
        "mr": ("निरोगी बियाणे वापरा, वरून पाणी देणे टाळा आणि बाधित झाडे नष्ट करा.", "हा रोग वेगाने पसरतो. आजच कृषी अधिकाऱ्यांशी संपर्क साधा."),
    },
    "bacterial": {
        "en": ("Use clean seed, sanitise tools and avoid working with wet plants.", "Remove badly affected leaves and confirm with an expert."),
        "hi": ("साफ बीज लें, औज़ार साफ करें और गीले पौधों को न छुएँ।", "ज़्यादा प्रभावित पत्तियाँ हटाएँ और विशेषज्ञ से पुष्टि कराएँ।"),
        "mr": ("स्वच्छ बियाणे वापरा, अवजारे निर्जंतुक करा आणि ओली झाडे हाताळू नका.", "जास्त बाधित पाने काढा आणि तज्ज्ञांकडून खात्री करा."),
    },
    "viral": {
        "en": ("Control insect carriers, sanitise hands and tools, plant resistant varieties.", "Remove infected plants; there is no spray that cures a virus."),
        "hi": ("रोग फैलाने वाले कीट रोकें, हाथ-औज़ार साफ रखें, प्रतिरोधी किस्में लगाएँ।", "संक्रमित पौधे हटाएँ; वायरस को ठीक करने वाली कोई दवा नहीं है।"),
        "mr": ("रोग पसरवणारे कीटक नियंत्रित करा, हात-अवजारे स्वच्छ ठेवा, प्रतिकारक वाण लावा.", "बाधित झाडे काढून टाका; विषाणू बरा करणारी फवारणी नाही."),
    },
    "mite": {
        "en": ("Monitor leaf undersides, reduce dust and water stress, protect natural predators.", "Ask an expert about a suitable miticide or neem-based option."),
        "hi": ("पत्तियों के नीचे जाँचें, धूल और पानी की कमी घटाएँ, मित्र कीट बचाएँ।", "उचित कीटनाशक या नीम आधारित उपाय के लिए विशेषज्ञ से पूछें।"),
        "mr": ("पानांच्या खालची बाजू तपासा, धूळ व पाण्याचा ताण कमी करा, मित्रकीटक जपा.", "योग्य कोळीनाशक किंवा निंबोळी उपायासाठी तज्ज्ञांचा सल्ला घ्या."),
    },
    "healthy": {
        "en": ("Keep up balanced watering, nutrition and regular field checks.", "No disease detected in this image. Keep monitoring."),
        "hi": ("संतुलित सिंचाई, पोषण और नियमित निगरानी जारी रखें।", "इस छवि में रोग नहीं मिला। निगरानी जारी रखें।"),
        "mr": ("संतुलित पाणी, पोषण आणि नियमित पाहणी सुरू ठेवा.", "या फोटोमध्ये रोग आढळला नाही. पाहणी सुरू ठेवा."),
    },
}


def describe(label: str, lang: str) -> dict:
    crop, disease, kind, symptoms = CLASSES[label]
    prevention, next_steps = ADVICE[kind][lang]
    return {"crop_name": crop, "disease_name": disease, "symptoms": symptoms,
            "prevention_tips": prevention, "next_steps": next_steps}
