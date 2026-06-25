import streamlit as st
import time

# إعدادات الصفحة الأساسية
st.set_page_config(
    page_title="نظام الاختبارات الإلكترونية الوزاري",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 1. إدارة حالة الاختبار (Session State)
if 'started' not in st.session_state:
    st.session_state.started = False
if 'current_index' not in st.session_state:
    st.session_state.current_index = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'end_time' not in st.session_state:
    st.session_state.end_time = None
if 'cheated' not in st.session_state:
    st.session_state.cheated = False

# استقبال إشارات الـ JavaScript
query_params = st.query_params
if "violation" in query_params and query_params["violation"] == "true":
    st.session_state.cheated = True

if "go_to_quiz" in query_params and query_params["go_to_quiz"] == "true" and not st.session_state.started:
    st.session_state.started = True
    st.session_state.end_time = time.time() + (2 * 60 * 60) # ساعتان
    st.query_params.clear()
    st.query_params["in_quiz"] = "true"
    st.rerun()

# 2. حقن التنسيقات وكود ملء الشاشة الفوري المربوط بنقرة الزر
st.markdown("""
    <style>
    body, .stApp {
        -webkit-user-select: none;
        -moz-user-select: none;
        -ms-user-select: none;
        user-select: none;
    }
    .stButton>button {
        width: 100%;
        background-color: #0056b3;
        color: white;
        font-weight: bold;
    }
    .timer-text {
        font-size: 24px;
        font-weight: bold;
        color: #dc3545;
        text-align: center;
        background-color: #f8f9fa;
        padding: 10px;
        border-radius: 10px;
        border: 1px solid #dee2e6;
    }
    /* تصميم مخصص لزر البدء الفوري لملء الشاشة */
    .custom-start-btn {
        display: block;
        width: 100%;
        background-color: #28a745;
        color: white;
        border: none;
        padding: 12px;
        font-size: 18px;
        font-weight: bold;
        border-radius: 8px;
        cursor: pointer;
        text-align: center;
        margin-top: 20px;
    }
    .custom-start-btn:hover {
        background-color: #218838;
    }
    </style>

    <script>
    // دالة لتشغيل ملء الشاشة فوراً عند نقر الزر
    function startQuizAndFullscreen() {
        var docEl = window.parent.document.documentElement;
        if (docEl.requestFullscreen) { docEl.requestFullscreen(); }
        else if (docEl.mozRequestFullScreen) { docEl.mozRequestFullScreen(); }
        else if (docEl.webkitRequestFullscreen) { docEl.webkitRequestFullscreen(); }
        else if (docEl.msRequestFullscreen) { docEl.msRequestFullscreen(); }
        
        // إرسال إشارة للبايثون لبدء عرض الأسئلة
        setTimeout(function(){
            window.parent.postMessage({type: 'streamlit:set_query_params', query_params: {go_to_quiz: 'true'}}, '*');
        }, 300);
    }

    // مراقبة الخروج من ملء الشاشة أو تغيير التبويب أثناء الاختبار
    function checkSecurity() {
        if (!document.fullscreenElement && !document.webkitFullscreenElement && !document.mozFullScreenElement && !document.msFullscreenElement) {
            triggerViolation();
        }
    }

    function triggerViolation() {
        if (window.location.href.includes("in_quiz=true")) {
            window.parent.postMessage({type: 'streamlit:set_query_params', query_params: {violation: 'true'}}, '*');
        }
    }

    document.addEventListener('fullscreenchange', checkSecurity);
    document.addEventListener('webkitfullscreenchange', checkSecurity);
    document.addEventListener('mozfullscreenchange', checkSecurity);
    document.addEventListener('MSFullscreenChange', checkSecurity);
    
    document.addEventListener('visibilitychange', function() {
        if (document.hidden) {
            triggerViolation();
        }
    });
    </script>
""", unsafe_allow_html=True)

# مصفوفة الأسئلة الـ 25
questions = [
    {"q": "Which statement best describes particles in a solid?", "options": ["Particles move freely past each other.", "Particles can be compressed into a smaller space.", "Particles take the shape of their container.", "Particles are packed closely together."], "answer": 3},
    {"q": "Which state of matter has a definite volume but changes its shape to match its container?", "options": ["Liquid", "Solid", "Plasma", "Gas"], "answer": 0},
    {"q": "What allows a liquid to flow and take the shape of its container?", "options": ["Its particles are fixed in a crystal pattern.", "Its particles can slide past each other.", "Its particles have completely overcome all attractive forces.", "Its particles stop moving."], "answer": 1},
    {"q": "Why do gases have no definite shape or volume?", "options": ["Their particles are fixed in one position.", "Their particles spread out and move freely.", "Their particles have very strong attractive forces.", "Their particles are unable to move."], "answer": 1},
    {"q": "According to the kinetic molecular theory, which statement correctly describes gas particles?", "options": ["They are fixed in place.", "They are in constant random motion.", "They are tightly packed together.", "They only move when heated."], "answer": 1},
    {"q": "The spaces between gas particles are:", "options": ["Very large compared with the size of the particles.", "Always equal to the size of the particles.", "Medium and similar to liquids.", "Very small and almost absent."], "answer": 0},
    {"q": "Arrange the states of matter according to the strength of attractive forces between particles from strongest to weakest.", "options": ["Solid -> Liquid -> Gas", "Gas -> Liquid -> Solid", "Liquid -> Solid -> Gas", "Solid -> Gas -> Liquid"], "answer": 0},
    {"q": "Which theory explains the behavior and motion of particles in gases?", "options": ["Atomic theory", "Structural theory", "Kinetic molecular theory", "Nuclear theory"], "answer": 2},
    {"q": "What does temperature represent in a substance?", "options": ["The total potential energy of all particles.", "The amount of heat stored in a solid only.", "The average kinetic energy of the particles of a substance.", "The total mass of the particles."], "answer": 2},
    {"q": "What is the term used to describe the temperature at which a solid becomes a liquid?", "options": ["Freezing point", "Boiling point", "Melting point", "Condensation point"], "answer": 2},
    {"q": "Which change of state occurs when a liquid turns into a solid?", "options": ["Melting", "Freezing", "Vaporization", "Sublimation"], "answer": 1},
    {"q": "What happens to the temperature of a substance during a thermal change of state (like melting)?", "options": ["It increases continuously.", "It decreases continuously.", "It stays constant until the change is complete.", "It fluctuates randomly."], "answer": 2},
    {"q": "The process of a gas changing directly into a solid without becoming a liquid is called:", "options": ["Sublimation", "Deposition", "Condensation", "Evaporation"], "answer": 1},
    {"q": "The process of a solid changing directly into a gas without becoming a liquid is called:", "options": ["Sublimation", "Deposition", "Vaporization", "Melting"], "answer": 0},
    {"q": "Which of the following describes condensation?", "options": ["Gas changing to liquid", "Liquid changing to gas", "Solid changing to liquid", "Liquid changing to solid"], "answer": 0},
    {"q": "When a substance evaporates, it absorbs thermal energy. This process is called:", "options": ["Exothermic change", "Endothermic change", "Chemical reaction", "Nuclear change"], "answer": 1},
    {"q": "An ecosystem consists of:", "options": ["Only living organisms.", "Only non-living components.", "Both biotic and abiotic components interacting together.", "Only weather patterns."], "answer": 2},
    {"q": "Which of the following is considered a biotic factor in an environment?", "options": ["Sunlight", "Water", "Plants", "Soil"], "answer": 2},
    {"q": "Which of the following is an abiotic factor?", "options": ["Bacteria", "Fungi", "Temperature", "Animals"], "answer": 2},
    {"q": "All the individuals of one species living in a particular area at the same time form a:", "options": ["Community", "Population", "Ecosystem", "Biosphere"], "answer": 1},
    {"q": "The greatest number of individuals of a species that an environment can support over a long period is called:", "options": ["Population density", "Growth rate", "Carrying capacity", "Biomass limit"], "answer": 2},
    {"q": "What is a major cause of the environment becoming threatened due to rapid human population growth?", "options": ["Decreased resource consumption", "Resources consumed too quickly", "More natural spaces created", "Slower urban expansion"], "answer": 1},
    {"q": "Converting organic waste (like food scraps) into useful soil nutrients is known as:", "options": ["Reducing", "Reusing", "Recycling", "Composting"], "answer": 3},
    {"q": "Converting used materials into new products to reduce waste is called:", "options": ["Reducing", "Reusing", "Recycling", "Composting"], "answer": 2},
    {"q": "Using fewer materials to produce less waste in the first place represents which action?", "options": ["Reduce", "Reuse", "Recycle", "Restore"], "answer": 0}
]

# 3. شاشة الحظر الأمني القسري
if st.session_state.cheated:
    st.error("🚨 تـنـبـيـه أمنـي نـظـامـي")
    st.subheader("تم إلغاء وضع ملء الشاشة أثناء الاختبار.")
    st.markdown("""
    **لقد قمت بمغادرة وضع ملء الشاشة أو تصفح نافذة أخرى أثناء سير الاختبار.**
    
    حسب التعليمات الوزارية، تم إنهاء جلستك الحالية وإلغاء جلستك فوراً لحماية نزاهة التقييم.
    """)
    if st.button("إعادة تحميل الصفحة والبدء من جديد 🔄"):
        st.query_params.clear()
        st.session_state.started = False
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.cheated = False
        st.rerun()

# 4. واجهة التعليمات مع زر البدء الجافاسكربتي الفوري
elif not st.session_state.started:
    st.title("🏛️ بوابة الاختبارات الوزارية التجريبية")
    st.subheader("مرحباً بك في نظام التقييم المحاكي للاختبارات الرسمية")
    
    st.warning(f"""
    **تعليمات هامة جداً قبل البدء لتجنب قفل النظام:**
    * عدد الأسئلة: **{len(questions)} سؤالاً** | الوقت المتاح: **ساعتان (120 دقيقة)**.
    * 🚨 بمجرد ضغطك على الزر الأخضر بالأسفل، **ستمتد الشاشة بالكامل تلقائياً فوراً**.
    * أي محاولة للخروج من وضع ملء الشاشة (الضغط على Esc)، أو تغيير التبويب للبحث، ستؤدي إلى **إلغاء اختبارك وظهور شاشة التحذير الأمني فوراً!**
    """)
    
    # الزر السحري المربوط مباشرة بالجافاسكربت للامتلاء الفوري
    st.markdown('<button class="custom-start-btn" onclick="startQuizAndFullscreen()">اضغط هنا لبدء الاختبار وملء الشاشة فوراً 🚀</button>', unsafe_allow_html=True)

# 5. واجهة سير الاختبار النشط
elif st.session_state.started and st.session_state.current_index < len(questions):
    
    remaining_time = int(st.session_state.end_time - time.time())
    
    if remaining_time <= 0:
        st.error("🚨 انتهى وقت الاختبار المخصص!")
        st.session_state.current_index = len(questions)
        st.rerun()
    
    hours, rem = divmod(remaining_time, 3600)
    mins, secs = divmod(rem, 60)
    st.markdown(f"<div class='timer-text'>الوقت المتبقي: {hours:02d}:{mins:02d}:{secs:02d}</div>", unsafe_allow_html=True)
    
    st.write("---")
    
    idx = st.session_state.current_index
    q_data = questions[idx]
    
    st.caption(f"السؤال {idx + 1} من {len(questions)}")
    st.progress((idx) / len(questions))
    
    st.subheader(q_data["q"])
    
    selected_option = st.radio(
        "اختر الإجابة الصحيحة المعبرة عن السؤال:",
        q_data["options"],
        index=None,
        key=f"q_{idx}"
    )
    
    st.write("")
    button_label = "السؤال التالي ➡️" if idx < len(questions) - 1 else "إنهاء الاختبار وحساب النتيجة 🏁"
    
    if st.button(button_label):
        if selected_option is not None:
            selected_idx = q_data["options"].index(selected_option)
            if selected_idx == q_data["answer"]:
                st.session_state.score += 1
            
            st.session_state.current_index += 1
            st.rerun()
        else:
            st.error("يرجى تحديد اختيار واحد أولاً لتتمكن من الانتقال.")

# 6. واجهة النتيجة الكلية
else:
    st.title("🏆 تم اكتمال الاختبار بنجاح")
    st.write("---")
    
    final_score = st.session_state.score
    total_q = len(questions)
    percentage = round((final_score / total_q) * 100)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="النسبة المئوية المحققة", value=f"{percentage}%")
    with col2:
        st.metric(label="عدد الإجابات الصحيحة", value=f"{final_score} / {total_q}")
        
    if percentage >= 50:
        st.success("أحسنت! لقد اجتزت التقييم بنجاح ومطابق لمعايير الوزارة.")
    else:
        st.error("تنبيه: نتيجتك أقل من درجة النجاح المطلوبة (50%).")
        
    if st.button("إعادة محاولة الاختبار من جديد"):
        st.query_params.clear()
        st.session_state.started = False
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.end_time = None
        st.rerun()
