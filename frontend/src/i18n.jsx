import { createContext, useContext, useEffect, useState } from 'react'

const ids = ['en', 'hi', 'mr']
// Each entry: [English, Hindi, Marathi]
const text = {
  selectCrop: ['Select the crop', 'फसल चुनें', 'पीक निवडा'],
  tip: ['Fill the photo with one leaf, on a plain background if possible.', 'फोटो में एक ही पत्ती बड़ी दिखाएँ, हो सके तो सादी पृष्ठभूमि रखें।', 'फोटोमध्ये एकच पान मोठे दिसू द्या, शक्य असल्यास साधी पार्श्वभूमी ठेवा.'],
  Tomato: ['Tomato', 'टमाटर', 'टोमॅटो'], Potato: ['Potato', 'आलू', 'बटाटा'], Apple: ['Apple', 'सेब', 'सफरचंद'], Grape: ['Grape', 'अंगूर', 'द्राक्ष'], Corn: ['Corn', 'मक्का', 'मका'],
  home: ['Home', 'होम', 'मुख्यपृष्ठ'],
  detect: ['Detect Disease', 'रोग पहचानें', 'रोग ओळखा'],
  history: ['Scan History', 'जाँच इतिहास', 'तपासणी इतिहास'],
  about: ['About', 'परिचय', 'माहिती'],
  hero: ['Detect Crop Diseases Early with AI', 'AI से फसल रोग जल्दी पहचानें', 'AI ने पिकांचे रोग लवकर ओळखा'],
  intro: ['Upload a photo of a leaf from tomato, potato, apple, grape or corn.', 'टमाटर, आलू, सेब, अंगूर या मक्का की पत्ती की फोटो अपलोड करें।', 'टोमॅटो, बटाटा, सफरचंद, द्राक्ष किंवा मक्याच्या पानाचा फोटो अपलोड करा.'],
  start: ['Start Detection', 'जाँच शुरू करें', 'तपासणी सुरू करा'],
  features: ['Features', 'विशेषताएँ', 'वैशिष्ट्ये'],
  f1: ['Upload or take a photo', 'फोटो अपलोड करें या खींचें', 'फोटो अपलोड करा किंवा काढा'],
  f2: ['Symptoms and prevention guidance', 'लक्षण और रोकथाम की जानकारी', 'लक्षणे आणि प्रतिबंधाची माहिती'],
  f3: ['Saved scan history', 'पिछली जाँच का इतिहास', 'मागील तपासण्यांचा इतिहास'],
  how: ['How it works', 'यह कैसे काम करता है', 'हे कसे काम करते'],
  s1: ['Take a clear photo of one leaf', 'एक पत्ती की साफ फोटो लें', 'एका पानाचा स्पष्ट फोटो घ्या'],
  s2: ['The AI model analyzes it', 'AI मॉडल उसका विश्लेषण करता है', 'AI मॉडेल त्याचे विश्लेषण करते'],
  s3: ['Read the result and next steps', 'परिणाम और अगले कदम पढ़ें', 'निकाल आणि पुढील पावले वाचा'],
  drop: ['Drag a leaf image here, or choose one (JPG/PNG, up to 5 MB)', 'पत्ती की छवि यहाँ खींचें या चुनें (JPG/PNG, 5 MB तक)', 'पानाचा फोटो येथे ओढा किंवा निवडा (JPG/PNG, 5 MB पर्यंत)'],
  choose: ['Choose image', 'छवि चुनें', 'फोटो निवडा'],
  camera: ['Use camera', 'कैमरा इस्तेमाल करें', 'कॅमेरा वापरा'],
  analyze: ['Analyze Image', 'छवि जाँचें', 'फोटो तपासा'],
  loading: ['Analyzing…', 'विश्लेषण हो रहा है…', 'विश्लेषण सुरू आहे…'],
  badFile: ['Choose a JPG or PNG under 5 MB.', '5 MB से छोटी JPG या PNG चुनें।', '5 MB पेक्षा लहान JPG किंवा PNG निवडा.'],
  failed: ['Could not reach the server or process the request.', 'सर्वर से संपर्क या अनुरोध पूरा नहीं हो सका।', 'सर्व्हरशी संपर्क किंवा विनंती पूर्ण होऊ शकली नाही.'],
  demo: ['DEMO MODE: no trained model is loaded. This is sample text, not an analysis of your image.', 'डेमो मोड: कोई प्रशिक्षित मॉडल नहीं है। यह नमूना जानकारी है, आपकी छवि का विश्लेषण नहीं।', 'डेमो मोड: प्रशिक्षित मॉडेल नाही. ही नमुना माहिती आहे, तुमच्या फोटोचे विश्लेषण नाही.'],
  low: ['Low confidence. Retake the photo or consult an expert.', 'विश्वास कम है। फोटो दोबारा लें या विशेषज्ञ से पूछें।', 'खात्री कमी आहे. फोटो पुन्हा घ्या किंवा तज्ज्ञांचा सल्ला घ्या.'],
  crop: ['Crop', 'फसल', 'पीक'], disease: ['Disease', 'रोग', 'रोग'], confidence: ['Confidence', 'विश्वास स्तर', 'खात्री पातळी'],
  symptoms: ['Symptoms', 'लक्षण', 'लक्षणे'], prevention: ['Prevention', 'रोकथाम', 'प्रतिबंध'], next: ['Next steps', 'अगले कदम', 'पुढील पावले'],
  empty: ['No saved scans yet.', 'अभी कोई जाँच सहेजी नहीं गई।', 'अजून कोणतीही तपासणी जतन नाही.'],
  view: ['View', 'देखें', 'पहा'],
  notSaved: ['This result was not saved to history.', 'यह परिणाम इतिहास में सहेजा नहीं गया।', 'हा निकाल इतिहासात जतन झाला नाही.'],
  aboutText: ['AgroVision AI helps farmers screen leaf photos for common diseases, so they can act early and reduce crop loss. A neural network trained on PlantVillage images compares your photo with 25 crop conditions.', 'AgroVision AI किसानों को पत्ती की फोटो से आम रोग पहचानने में मदद करता है, ताकि वे जल्दी कदम उठाकर नुकसान घटा सकें। PlantVillage छवियों पर प्रशिक्षित नेटवर्क आपकी फोटो को 25 स्थितियों से मिलाता है।', 'AgroVision AI शेतकऱ्यांना पानाच्या फोटोवरून सामान्य रोग ओळखण्यास मदत करते, जेणेकरून ते लवकर कृती करून नुकसान कमी करू शकतील. PlantVillage फोटोंवर प्रशिक्षित नेटवर्क तुमचा फोटो 25 स्थितींशी तुलना करते.'],
  disclaimer: ['AI-assisted screening tool only. It does not replace agricultural experts.', 'यह केवल AI-सहायता वाली प्रारंभिक जाँच है। यह कृषि विशेषज्ञ का विकल्प नहीं है।', 'ही केवळ AI-सहाय्यित प्राथमिक तपासणी आहे. ती कृषी तज्ज्ञांचा पर्याय नाही.'],
}

const Ctx = createContext(null)
export function LangProvider({ children }) {
  const [lang, setLang] = useState(() => localStorage.getItem('lang') || 'en')
  useEffect(() => { localStorage.setItem('lang', lang); document.documentElement.lang = lang }, [lang])
  const t = (key) => text[key][ids.indexOf(lang)] ?? text[key][0]
  return <Ctx.Provider value={{ lang, setLang, t }}>{children}</Ctx.Provider>
}
export const useLang = () => useContext(Ctx)
