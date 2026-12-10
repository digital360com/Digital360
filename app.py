import streamlit as st
from services.database import init_db, get_stats, get_recent_results, save_result, get_lessons, add_lesson
from services.ai_demo import adapt_lesson
from services.adaptation import get_next_activity
from utils.translations import T

st.set_page_config(page_title="INCLUIA DIGITAL 360", page_icon="🌍", layout="wide")
init_db()

if "lang" not in st.session_state: st.session_state.lang = "Français"
if "page" not in st.session_state: st.session_state.page = "Accueil"
if "student_score" not in st.session_state: st.session_state.student_score = 0
if "student_attempts" not in st.session_state: st.session_state.student_attempts = 0
if "student_step" not in st.session_state: st.session_state.student_step = 0

ar = st.session_state.lang == "العربية"
st.markdown("""
<style>
.stApp {background:#f4f8fc;}
section[data-testid="stSidebar"] {background:#102f50;}
section[data-testid="stSidebar"] * {color:white !important;}
.hero {padding:2rem;border-radius:20px;background:linear-gradient(120deg,#102f50,#159eaa);color:white;}
.hero h1,.hero h2,.hero p {color:white !important;}
.kpi {background:white;padding:18px;border-radius:14px;border:1px solid #e5edf4;}
div.stButton>button {border-radius:10px;font-weight:600;min-height:42px;}
.small-muted {color:#62758a;font-size:0.9rem;}
</style>
""", unsafe_allow_html=True)

def go(p):
    st.session_state.page = p

with st.sidebar:
    st.markdown("## 🌍 INCLUIA")
    st.caption("DIGITAL 360")
    st.selectbox("Langue / اللغة", ["Français", "العربية"], key="lang")
    st.divider()
    items = ["Accueil", "Espace enseignant", "Studio pédagogique IA", "Espace élève", "Learning Analytics"]
    for item in items:
        if st.button(item, use_container_width=True, key="nav_"+item):
            go(item)
    st.divider()
    st.caption("Prototype éducatif — données fictives")
    st.caption("L'école qui s'adapte à chaque élève.")

page = st.session_state.page
if ar:
    st.markdown('<div dir="rtl">', unsafe_allow_html=True)

if page == "Accueil":
    st.markdown("""
    <div class="hero">
      <h1>🌍 INCLUIA DIGITAL 360</h1>
      <h3>Un même objectif, plusieurs chemins pour apprendre.</h3>
      <p>L'école qui s'adapte à chaque élève.</p>
      <p>Une plateforme éducative inclusive qui aide les enseignants à différencier les contenus et accompagne chaque élève à son rythme.</p>
    </div>""", unsafe_allow_html=True)
    st.write("")
    st.subheader("Bienvenue dans votre espace d'apprentissage")
    st.write("Découvrez une expérience qui combine adaptation pédagogique, activités interactives et suivi des progrès.")
    c1,c2,c3 = st.columns(3)
    with c1:
        st.markdown("### 👩‍🏫 Enseignant")
        st.write("Créer des leçons, préparer des variantes et consulter les résultats.")
        if st.button("Ouvrir l'espace enseignant", key="home_teacher"): go("Espace enseignant"); st.rerun()
    with c2:
        st.markdown("### 🧠 Studio intelligent")
        st.write("Transformer un contenu en plusieurs formats accessibles.")
        if st.button("Découvrir le studio IA", key="home_ai"): go("Studio pédagogique IA"); st.rerun()
    with c3:
        st.markdown("### 🎒 Élève")
        st.write("Apprendre, s'entraîner et recevoir des indices adaptés.")
        if st.button("Commencer à apprendre", key="home_student"): go("Espace élève"); st.rerun()
    st.divider()
    st.subheader("Les 4 piliers d'INCLUIA")
    cols=st.columns(4)
    for col,(ico,title,desc) in zip(cols,[("🧩","Inclusion","Plusieurs façons d'accéder au savoir."),("✨","Différenciation","Des contenus adaptés à l'objectif."),("🔁","Adaptation","Des activités ajustées aux réponses."),("📊","Suivi","Des progrès visibles pour l'enseignant.")]):
        with col:
            st.markdown(f"### {ico} {title}")
            st.caption(desc)
    st.info("Mode démonstration : les exemples et résultats sont fictifs. Les contenus proposés par le studio doivent être vérifiés par l'enseignant avant utilisation.")

elif page == "Espace enseignant":
    st.title("👩‍🏫 Espace enseignant")
    st.caption("Préparez une leçon, définissez un objectif et publiez des ressources après validation.")
    with st.form("lesson_form"):
        title=st.text_input("Titre de la leçon", "Les fractions")
        subject=st.selectbox("Matière", ["Mathématiques","Français","Arabe","Sciences"])
        level=st.selectbox("Niveau", ["2e année primaire","3e année primaire","4e année primaire","5e année primaire","6e année primaire"])
        objective=st.text_area("Objectif pédagogique", "Comprendre et identifier une fraction simple.")
        content=st.text_area("Contenu de la leçon", "Une fraction représente une ou plusieurs parts égales d'un tout.")
        submitted=st.form_submit_button("Enregistrer la leçon")
        if submitted:
            if title.strip() and objective.strip() and content.strip():
                add_lesson(title,subject,level,objective,content)
                st.success("Leçon enregistrée dans la base de démonstration.")
            else: st.error("Veuillez remplir tous les champs.")
    st.divider()
    st.subheader("Leçons enregistrées")
    lessons=get_lessons()
    if lessons:
        for lesson in lessons:
            with st.expander(f"{lesson[1]} — {lesson[2]} / {lesson[3]}"):
                st.write("**Objectif :**",lesson[4])
                st.write(lesson[5])
    else: st.info("Aucune leçon enregistrée pour le moment.")

elif page == "Studio pédagogique IA":
    st.title("🧠 Studio pédagogique intelligent")
    st.caption("Mode démonstration sans connexion à une API externe.")
    title=st.text_input("Titre du contenu", "Les fractions")
    objective=st.text_input("Objectif pédagogique", "Comprendre et identifier une fraction simple.")
    content=st.text_area("Contenu initial", "Une fraction représente une partie d'un tout partagé en parts égales.")
    if st.button("✨ Générer les adaptations"):
        if not content.strip() or not objective.strip():
            st.error("Ajoutez un contenu et un objectif.")
        else:
            st.session_state.generated=adapt_lesson(title,objective,content)
    if "generated" in st.session_state:
        st.success("Propositions de démonstration générées. Elles doivent être relues et validées par l'enseignant.")
        for name,body in st.session_state.generated.items():
            with st.expander(name, expanded=True):
                st.write(body)
                st.button("Valider cette version", key="validate_"+name, on_click=lambda n=name: st.session_state.update({"validated_version":n}))
        if st.session_state.get("validated_version"):
            st.info("Version sélectionnée pour validation humaine : "+st.session_state.validated_version)

elif page == "Espace élève":
    st.title("🎒 Mon espace d'apprentissage")
    st.write("Bonjour Lina ! Aujourd'hui, découvrons les fractions. 🌟")
    st.progress(min(st.session_state.student_attempts/3,1.0), text=f"Progression de cette activité : {min(st.session_state.student_attempts,3)}/3 étapes")
    st.subheader("🍕 Une pizza à partager")
    st.write("La pizza est divisée en quatre parts égales. Une part est colorée.")
    st.markdown("""
    <div style="display:flex;justify-content:center;padding:15px">
    <svg width="220" height="220" viewBox="0 0 220 220" role="img" aria-label="Pizza divisée en quatre parts égales, une part colorée">
    <circle cx="110" cy="110" r="92" fill="#ffd66b" stroke="#b87924" stroke-width="5"/>
    <path d="M110 110 L110 18 A92 92 0 0 1 202 110 Z" fill="#f28b45" stroke="#fff" stroke-width="3"/>
    <path d="M110 110 L202 110 A92 92 0 0 1 110 202 Z" fill="#ffd66b" stroke="#fff" stroke-width="3"/>
    <path d="M110 110 L110 202 A92 92 0 0 1 18 110 Z" fill="#ffd66b" stroke="#fff" stroke-width="3"/>
    <path d="M110 110 L18 110 A92 92 0 0 1 110 18 Z" fill="#ffd66b" stroke="#fff" stroke-width="3"/>
    <circle cx="145" cy="62" r="7" fill="#a83c2a"/><circle cx="169" cy="86" r="7" fill="#a83c2a"/>
    </svg></div>""", unsafe_allow_html=True)
    st.markdown("### Question 1")
    st.write("Quelle fraction représente une part sur quatre ?")
    answer=st.radio("Choisis une réponse :", ["1/2","1/3","1/4","4/1"], index=None, horizontal=True)
    if st.button("Vérifier ma réponse", disabled=answer is None):
        st.session_state.student_attempts += 1
        if answer=="1/4":
            st.session_state.student_score += 1
            st.session_state.student_feedback="correct"
            save_result("Lina", "Fractions — identifier 1/4", True)
        else:
            st.session_state.student_feedback="retry"
            save_result("Lina", "Fractions — identifier 1/4", False)
    feedback=st.session_state.get("student_feedback")
    if feedback=="correct":
        st.success("Bravo ! 🎉 Une part sur quatre représente 1/4. Tu peux passer à l'étape suivante.")
        if st.button("Exercice supplémentaire"):
            st.session_state.student_step=1
            st.rerun()
    elif feedback=="retry":
        st.warning("Ce n'est pas grave, essayons autrement !")
        st.info("Indice : le chiffre du bas indique le nombre total de parts égales. La pizza contient quatre parts.")
        st.markdown("**Visualisation :** 1 part colorée parmi 4 parts au total = 1/4.")
    if st.session_state.student_step==1:
        st.divider()
        st.subheader("⭐ Défi supplémentaire")
        a2=st.radio("Si 2 parts sur 4 sont coloriées, quelle fraction est coloriée ?",["1/4","2/4","3/4"],index=None,key="q2")
        if st.button("Vérifier le défi",disabled=a2 is None):
            if a2=="2/4": st.success("Excellent ! 2 parts sur 4 = 2/4.")
            else: st.info("Compte les parts coloriées, puis le nombre total de parts.")
    st.caption("Profil de démonstration fictif : Lina. Aucun diagnostic ni comparaison publique entre élèves.")

elif page == "Learning Analytics":
    st.title("📊 Learning Analytics")
    st.caption("Données entièrement fictives, créées pour la démonstration.")
    stats=get_stats()
    a,b,c=st.columns(3)
    a.metric("Tentatives enregistrées",stats["attempts"])
    b.metric("Taux de réussite",f'{stats["success_rate"]}%')
    c.metric("Leçons créées",len(get_lessons()))
    st.subheader("Résultats de l'activité : fractions")
    recent=get_recent_results()
    if recent:
        st.dataframe([{"Élève fictif":r[1],"Activité":r[2],"Résultat":"Réussi" if r[3] else "À renforcer","Date":r[4]} for r in recent],use_container_width=True,hide_index=True)
    else:
        st.info("Aucun résultat pour le moment. Réalisez l'activité dans l'espace élève pour alimenter ce tableau.")
    st.subheader("Pistes de remédiation")
    st.markdown("- Représenter les fractions avec des objets concrets et des schémas.\n- Faire verbaliser le nombre total de parts et le nombre de parts considérées.\n- Proposer une nouvelle tentative avec un support visuel différent.")
    st.warning("Les indicateurs servent à guider l'accompagnement pédagogique. Ils ne constituent ni un diagnostic ni une évaluation définitive de l'élève.")

if ar:
    st.markdown('</div>', unsafe_allow_html=True)
