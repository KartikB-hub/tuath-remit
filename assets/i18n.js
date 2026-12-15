// Text for the concern route and landing page in the five languages of Tuath Remit's customers.
// Non-English text was written by the author with AI help and has NOT yet been checked by a native speaker.
// (Action 3 in the board memo: language leads check every string before real use.)
window.I18N = {
  en: {
    name: "English", title: "Raise a concern",
    intro: "Write in your own language. A person who speaks it will read it first, not a machine.",
    lang: "Your language", type: "What is it about?",
    types: ["A scam or fraud report I made", "I was not understood", "Something else"],
    msg: "Your message", ref: "Report number (if you have one)", send: "Send",
    note: "Simulation: this is kept only in this browser. Please do not type real personal details.",
    yourRef: "Your reference", check: "Check a reference", checkBtn: "Show status", notFound: "No concern with that reference in this browser.",
    steps: ["Received", "Read by a person who speaks your language", "Financial Crime team checking", "Answered in your language"],
    lp_h1: "If you report a scam in your language, a person who speaks it should read it.",
    lp_cta: "Raise a concern in your language"
  },
  tl: {
    name: "Tagalog", title: "Magpadala ng alalahanin",
    intro: "Sumulat sa sarili mong wika. Isang taong marunong nito ang unang babasa, hindi makina.",
    lang: "Iyong wika", type: "Tungkol saan ito?",
    types: ["Scam o fraud na inireport ko", "Hindi ako naintindihan", "Iba pa"],
    msg: "Iyong mensahe", ref: "Numero ng report (kung mayroon)", send: "Ipadala",
    note: "Simulasyon: nasa browser mo lamang ito. Huwag maglagay ng totoong personal na detalye.",
    yourRef: "Iyong reference", check: "Tingnan ang isang reference", checkBtn: "Ipakita ang status", notFound: "Walang alalahanin na may ganitong reference sa browser na ito.",
    steps: ["Natanggap", "Binasa ng taong marunong ng iyong wika", "Sinusuri ng Financial Crime team", "Sinagot sa iyong wika"],
    lp_h1: "Kapag nag-report ka ng scam sa sarili mong wika, dapat isang taong marunong nito ang bumasa.",
    lp_cta: "Magpadala ng alalahanin sa iyong wika"
  },
  pt: {
    name: "Português", title: "Envie uma preocupação",
    intro: "Escreva na sua língua. Uma pessoa que fala a sua língua vai ler primeiro, não uma máquina.",
    lang: "Sua língua", type: "Sobre o que é?",
    types: ["Um golpe ou fraude que eu relatei", "Não fui entendido(a)", "Outra coisa"],
    msg: "Sua mensagem", ref: "Número do relato (se tiver)", send: "Enviar",
    note: "Simulação: fica apenas neste navegador. Não escreva dados pessoais reais.",
    yourRef: "Sua referência", check: "Ver uma referência", checkBtn: "Mostrar status", notFound: "Nenhuma preocupação com essa referência neste navegador.",
    steps: ["Recebido", "Lido por uma pessoa que fala a sua língua", "Equipe de Crimes Financeiros verificando", "Respondido na sua língua"],
    lp_h1: "Se você relatar um golpe na sua língua, uma pessoa que fala essa língua deve ler.",
    lp_cta: "Envie uma preocupação na sua língua"
  },
  hi: {
    name: "हिंदी", title: "अपनी चिंता भेजें",
    intro: "अपनी भाषा में लिखें। पहले इसे आपकी भाषा जानने वाला व्यक्ति पढ़ेगा, मशीन नहीं।",
    lang: "आपकी भाषा", type: "यह किस बारे में है?",
    types: ["मेरी धोखाधड़ी की रिपोर्ट", "मेरी बात समझी नहीं गई", "कुछ और"],
    msg: "आपका संदेश", ref: "रिपोर्ट नंबर (अगर हो)", send: "भेजें",
    note: "सिमुलेशन: यह केवल इसी ब्राउज़र में रहता है। असली निजी जानकारी न लिखें।",
    yourRef: "आपका रेफ़रेंस", check: "रेफ़रेंस देखें", checkBtn: "स्थिति दिखाएँ", notFound: "इस ब्राउज़र में इस रेफ़रेंस की कोई चिंता नहीं मिली।",
    steps: ["प्राप्त हुआ", "आपकी भाषा जानने वाले व्यक्ति ने पढ़ा", "फ़ाइनेंशियल क्राइम टीम जाँच रही है", "आपकी भाषा में जवाब दिया गया"],
    lp_h1: "अगर आप अपनी भाषा में धोखाधड़ी की रिपोर्ट करते हैं, तो उसे वह भाषा जानने वाला व्यक्ति पढ़े।",
    lp_cta: "अपनी भाषा में चिंता भेजें"
  },
  yo: {
    name: "Yorùbá", title: "Fi ìṣòro rẹ ránṣẹ́",
    intro: "Kọ ní èdè rẹ. Ènìyàn tó gbọ́ èdè náà ni yóò kọ́kọ́ kà á, kì í ṣe ẹ̀rọ.",
    lang: "Èdè rẹ", type: "Kí ni ó jẹ mọ́?",
    types: ["Ìròyìn jìbìtì tí mo ṣe", "Wọn kò gbọ́ ohun tí mo sọ", "Nǹkan míràn"],
    msg: "Ọ̀rọ̀ rẹ", ref: "Nọ́mbà ìròyìn (tí o bá ní)", send: "Fi ránṣẹ́",
    note: "Àfihàn nìkan ni: ó wà nínú ẹ̀rọ aṣàwákiri yìí nìkan. Má ṣe kọ àlàyé ara ẹni tòótọ́.",
    yourRef: "Nọ́mbà ìtọ́kasí rẹ", check: "Wo nọ́mbà ìtọ́kasí", checkBtn: "Fi ipò hàn", notFound: "Kò sí ìṣòro pẹ̀lú nọ́mbà yìí nínú ẹ̀rọ aṣàwákiri yìí.",
    steps: ["A ti gbà á", "Ẹni tó gbọ́ èdè rẹ ti kà á", "Ẹgbẹ́ Financial Crime ń ṣàyẹ̀wò rẹ̀", "A ti dáhùn ní èdè rẹ"],
    lp_h1: "Tí o bá ròyìn jìbìtì ní èdè rẹ, ẹni tó gbọ́ èdè náà ló yẹ kó kà á.",
    lp_cta: "Fi ìṣòro rẹ ránṣẹ́ ní èdè rẹ"
  }
};
window.LANG_EN_NAME = { en: "English", tl: "Tagalog", pt: "Portuguese", hi: "Hindi", yo: "Yoruba" };
