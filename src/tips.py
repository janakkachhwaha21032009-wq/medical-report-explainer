# General lifestyle tips only. No medicine doses, no extreme diets.
# Review every line against NHS / MedlinePlus (or a doctor) before publishing.

LABELS = {
    "en": {
        "title": "What can I do?",
        "do": "Things that may help",
        "avoid": "Things to avoid",
        "urgent_title": "Get medical help quickly if you have:",
        "urgent": "chest pain, trouble breathing, fainting, confusion, a high fever, or bleeding that does not stop.",
        "note": "These are general tips, not medical advice. Please follow your doctor's advice.",
    },
    "hi": {
        "title": "Main kya kar sakta/sakti hoon?",
        "do": "Yeh cheezein madad kar sakti hain",
        "avoid": "In cheezon se bachein",
        "urgent_title": "Turant doctor ke paas jayein agar:",
        "urgent": "seene mein dard, saans lene mein dikkat, behoshi, confusion, tez bukhar, ya aisa khoon behna jo ruk na raha ho.",
        "note": "Yeh sirf general tips hain, medical advice nahi. Apne doctor ki salah zaroor maanein.",
    },
}

GENERAL_NORMAL = {
    "en": {"do": ["Keep up balanced meals, regular activity, good sleep and regular check-ups."], "avoid": []},
    "hi": {"do": ["Santulit khana, regular activity, achhi neend aur regular check-up jaari rakhein."], "avoid": []},
}

TIPS = {
    "en": {
        "hemoglobin": {
            "LOW": {
                "do": [
                    "Eat iron-rich foods such as leafy greens, dal, beans, chickpeas, eggs, or meat if you eat it.",
                    "Add a vitamin C food (lemon, orange, amla) to the same meal; it helps your body absorb iron.",
                    "Have tea or coffee between meals instead of with meals, because it can reduce iron absorption.",
                ],
                "avoid": [
                    "Do not start iron tablets or other supplements on your own; too much iron can be harmful. Ask a doctor first.",
                    "Do not ignore ongoing tiredness, dizziness or breathlessness.",
                ],
            },
            "HIGH": {
                "do": [
                    "Drink enough water through the day.",
                    "If you smoke, ask a doctor or counsellor for help to quit, since smoking can raise this value.",
                ],
                "avoid": ["Do not take iron supplements unless a doctor prescribed them."],
            },
        },
        "wbc": {
            "LOW": {
                "do": [
                    "Wash your hands often and keep your food and water clean.",
                    "Rest well and eat regular, balanced meals.",
                ],
                "avoid": [
                    "Stay away from people who are sick when you can.",
                    "Do not take antibiotics or other medicines on your own.",
                ],
            },
            "HIGH": {
                "do": [
                    "Rest and drink enough fluids.",
                    "Note any symptoms (fever, pain, cough) and tell your doctor.",
                ],
                "avoid": ["Do not take antibiotics on your own; they only work for some causes and can cause harm."],
            },
        },
        "platelets": {
            "LOW": {
                "do": ["Use a soft toothbrush and be careful with sharp tools and rough activities to avoid cuts and bruises."],
                "avoid": [
                    "Do not take painkillers such as aspirin or ibuprofen on your own, because they can increase bleeding.",
                    "Do not ignore bleeding gums, nosebleeds that are hard to stop, or large bruises.",
                ],
            },
            "HIGH": {
                "do": ["Tell your doctor about any recent infection, surgery or illness, and about all medicines you take."],
                "avoid": ["Do not try home remedies or supplements to bring this number down; the cause needs to be found by a doctor."],
            },
        },
        "creatinine": {
            "LOW": {
                "do": [
                    "Eat regular, balanced meals.",
                    "Tell your doctor about any recent weight loss or muscle weakness.",
                ],
                "avoid": ["Do not start supplements or special diets on your own."],
            },
            "HIGH": {
                "do": [
                    "Drink water normally through the day (not too little, and no need for extreme amounts).",
                    "Make a list of every medicine, herbal product and supplement you take and show it to your doctor.",
                    "Ask your doctor to check your blood pressure and repeat the test.",
                ],
                "avoid": [
                    "Avoid painkillers such as ibuprofen or diclofenac unless a doctor says they are safe for you.",
                    "Avoid body-building or creatine supplements and herbal products without asking a doctor; some can raise this value or affect the kidneys.",
                    "Do not cut protein or start extreme diets on your own.",
                ],
            },
        },
        "hba1c": {
            "LOW": {
                "do": [
                    "Eat regular, balanced meals.",
                    "Tell your doctor about recent blood loss, a blood transfusion or any long-term health problems, because these can affect this test.",
                ],
                "avoid": [
                    "Do not skip meals or start strict diets.",
                    "Do not ignore shakiness, sweating or confusion; get medical help.",
                ],
            },
            "HIGH": {
                "do": [
                    "Choose whole grains, vegetables, dal and fruit more often than sweets and sugary drinks.",
                    "Move more, for example a 30 minute walk on most days, if your doctor says it is fine for you.",
                    "Sleep well and manage stress; both affect blood sugar.",
                    "Ask your doctor about a repeat test.",
                ],
                "avoid": [
                    "Avoid sugary drinks, sweets and large portions of refined or fried foods.",
                    "Do not follow crash diets or stop or change any medicine on your own.",
                ],
            },
        },
    },
    "hi": {
        "hemoglobin": {
            "LOW": {
                "do": [
                    "Iron se bharpoor cheezein khayein, jaise hari patedaar sabziyan, dal, rajma, chhole, ande, ya non-veg agar aap khate hain.",
                    "Isi khane ke saath vitamin C wali cheez (nimbu, santra, amla) lein; isse sharir iron achhe se absorb karta hai.",
                    "Chai ya coffee khane ke saath nahi, khane ke beech mein piyein, kyunki yeh iron absorption kam kar sakti hai.",
                ],
                "avoid": [
                    "Doctor se poochhe bina iron ki goliyan ya supplements na lein; zyada iron nuksaan kar sakta hai.",
                    "Lagatar thakaan, chakkar ya saans phoolne ko nazarandaz na karein.",
                ],
            },
            "HIGH": {
                "do": [
                    "Din bhar paryapt paani piyein.",
                    "Agar aap smoking karte hain, toh chhodne ke liye doctor ya counsellor se madad lein, kyunki smoking yeh value badha sakti hai.",
                ],
                "avoid": ["Doctor ke likhe bina iron supplements na lein."],
            },
        },
        "wbc": {
            "LOW": {
                "do": [
                    "Haath baar-baar dhoyein aur khane-peene ki safai ka dhyan rakhein.",
                    "Achhi neend lein aur santulit khana khayein.",
                ],
                "avoid": [
                    "Jahan tak ho sake bimaar logon se doori rakhein.",
                    "Apne aap antibiotics ya dusri dawaiyan na lein.",
                ],
            },
            "HIGH": {
                "do": [
                    "Aaram karein aur paani zyada piyein.",
                    "Koi bhi lakshan (bukhar, dard, khansi) note karke doctor ko batayein.",
                ],
                "avoid": ["Apne aap antibiotics na lein; yeh sirf kuch karanon mein kaam karte hain aur nuksaan bhi kar sakte hain."],
            },
        },
        "platelets": {
            "LOW": {
                "do": ["Naram toothbrush use karein aur tez auzaar ya rough activity se bachein, taaki kat-chot aur neel na padein."],
                "avoid": [
                    "Apne aap aspirin ya ibuprofen jaisi dard ki dawaiyan na lein, kyunki yeh khoon behna badha sakti hain.",
                    "Masoodon se khoon aana, nakseer jo na ruke, ya bade neel ke nishaan ko nazarandaz na karein.",
                ],
            },
            "HIGH": {
                "do": ["Haal hi mein hui kisi infection, surgery ya bimari ke baare mein aur apni sabhi dawaiyon ke baare mein doctor ko batayein."],
                "avoid": ["Is number ko kam karne ke liye gharelu nuskhe ya supplements na aazmayein; iska karan doctor hi dhoondh sakte hain."],
            },
        },
        "creatinine": {
            "LOW": {
                "do": [
                    "Regular aur santulit khana khayein.",
                    "Haal hi mein weight kam hua ho ya muscles mein kamzori ho toh doctor ko batayein.",
                ],
                "avoid": ["Apne aap supplements ya special diet shuru na karein."],
            },
            "HIGH": {
                "do": [
                    "Din bhar normal tareeke se paani piyein (na bahut kam, na zarurat se zyada).",
                    "Jo bhi dawaiyan, herbal cheezein aur supplements aap lete hain unki list banakar doctor ko dikhayein.",
                    "Doctor se blood pressure check karwane aur test dobara karwane ko kahein.",
                ],
                "avoid": [
                    "Ibuprofen ya diclofenac jaisi dard ki dawaiyan tab tak na lein jab tak doctor na kahe ki aapke liye safe hain.",
                    "Body-building ya creatine supplements aur herbal cheezein doctor se poochhe bina na lein; kuch yeh value badha sakti hain ya kidney par asar daal sakti hain.",
                    "Apne aap protein kam na karein aur extreme diet shuru na karein.",
                ],
            },
        },
        "hba1c": {
            "LOW": {
                "do": [
                    "Regular aur santulit khana khayein.",
                    "Haal hi mein khoon ka behna, blood transfusion, ya koi lambi bimari ho toh doctor ko batayein, kyunki yeh is test ko prabhavit kar sakte hain.",
                ],
                "avoid": [
                    "Khana skip na karein aur strict diet shuru na karein.",
                    "Kaanpna, pasina aana ya confusion ho toh nazarandaz na karein; turant medical madad lein.",
                ],
            },
            "HIGH": {
                "do": [
                    "Mithai aur meethe drinks ki jagah sabut anaj, sabziyan, dal aur phal zyada khayein.",
                    "Zyada chalein-phirein, jaise zyadatar dinon mein 30 minute ki walk, agar doctor kahe ki aapke liye theek hai.",
                    "Achhi neend lein aur stress sambhalein; dono blood sugar par asar daalte hain.",
                    "Doctor se test dobara karwane ke baare mein poochhein.",
                ],
                "avoid": [
                    "Meethe drinks, mithai aur zyada refined ya talli hui cheezon se bachein.",
                    "Crash diet na karein aur apne aap koi dawai band ya change na karein.",
                ],
            },
        },
    },
}

def get_tips(test, status, lang="en"):
    if status == "NORMAL":
        return GENERAL_NORMAL.get(lang)
    return TIPS.get(lang, {}).get(test, {}).get(status)

def render_tips(st, test, status, lang="en"):
    t = get_tips(test, status, lang)
    if not t:
        return
    L = LABELS[lang]
    with st.expander(L["title"]):
        if t["do"]:
            st.markdown(f"**{L['do']}**")
            for item in t["do"]:
                st.markdown(f"- {item}")
        if t["avoid"]:
            st.markdown(f"**{L['avoid']}**")
            for item in t["avoid"]:
                st.markdown(f"- {item}")
        if status != "NORMAL":
            st.markdown(f"**{L['urgent_title']}** {L['urgent']}")
        st.caption(L["note"])
