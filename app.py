import streamlit as st
import sqlite3
import os
import base64

# إعداد الصفحة
st.set_page_config(page_title="المكتبة الذكية - الراشيدية", layout="wide")

# إنشاء مجلد للكتب
if not os.path.exists("books_files"):
    os.makedirs("books_files")

# --- تهيئة قاعدة البيانات ---
def init_db():
    conn = sqlite3.connect("library.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS books 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, dept TEXT, sem TEXT, path TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS extra_books 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, dept TEXT, sem TEXT, path TEXT)''')
    conn.commit()
    conn.close()

init_db()

# --- نظام الدخول الأكاديمي المعدل ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("<h1 style='text-align: center;'>🎓 بوابة الدخول الموحدة - لطلبة الرشيدية</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 2])
    with col1:
        email_prefix = st.text_input("البريد الأكاديمي:", placeholder="nom.prenom")
    with col2:
        st.markdown("<br><div style='padding-top: 10px; font-weight: bold;'>@edu.umi.ac.ma</div>", unsafe_allow_html=True)
    
    password = st.text_input("كلمة السر:", type="password")
    
    # التوجيه للتواصل عبر فيسبوك
    st.markdown("""
        <div style="background-color: #f8f9fa; padding: 10px; border-radius: 5px; text-align: center; margin-top: 10px; border: 1px solid #ddd;">
            لإضافة مواد أو كتب جديدة، يرجى التواصل معي عبر فيسبوك: 
            <a href="https://www.facebook.com/profile.php?id=100093495249631" style="font-weight: bold; color: #007bff; text-decoration: none;">LAHCEN OUKHOUAOU</a>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("دخول"):
        if email_prefix:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("يرجى إدخال اسم المستخدم الخاص بك قبل @edu.umi.ac.ma")
    st.stop()

# --- التنسيق الجمالي (CSS) ---
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Amiri&display=swap');
        .header-container { display: flex; justify-content: space-between; align-items: center; margin-top: -50px; margin-bottom: 30px; }
        .uthmani-text { font-family: 'Amiri', serif; font-size: 1.1em; color: #333; text-align: right; }
        .brand-text { font-size: 1.5em; font-weight: bold; color: #bba14f; }
        div[data-testid="stSelectbox"]:has(input[aria-label*="الشعبة"]) div[data-baseweb="select"] { border: 2px solid #2ecc71 !important; border-radius: 8px !important; }
        div[data-testid="stSelectbox"]:has(input[aria-label*="الفصل"]) div[data-baseweb="select"] { border: 2px solid #f1c40f !important; border-radius: 8px !important; }
        div[data-testid="stExpander"] { background-color: #f1c40f !important; border: none; }
        .welcome-box { background: linear-gradient(135deg, #bba14f, #d4af37); padding: 30px; border-radius: 15px; color: white; text-align: center; margin-bottom: 30px; box-shadow: 0 8px 16px rgba(0,0,0,0.2); }
    </style>
""", unsafe_allow_html=True)

# --- الهيدر ---
st.markdown("""
    <div class="header-container">
        <div class="brand-text">ℒ - 𝒪</div>
        <div class="uthmani-text">
            بسم الله الرحمن الرحيم، الحمد لله الذي بنعمته تتم الصالحات.<br>
            <span style="margin-right: 50px;">اللهم صل على سيدنا محمد وعلى آله وصحبه وسلم.</span>
        </div>
    </div>
""", unsafe_allow_html=True)

def get_image_base64(path):
    try:
        with open(path, "rb") as image_file:
            return f"data:image/png;base64,{base64.b64encode(image_file.read()).decode()}"
    except: return ""

departments = ["الفلسفة التطبيقية", "القانون (عام)", "القانون (خاص)", "الدراسات العربية", "الدراسات الإسلامية", "الدراسات الإنجليزية", "الدراسات الفرنسية", "الإقتصاد"]
semesters = ["S1", "S2", "S3", "S4", "S5", "S6"]

# --- الشريط الجانبي ---
with st.sidebar:
    img_data = get_image_base64("logo.png")
    st.markdown(f"""
        <div style="text-align: center;">
            <img src="{img_data}" style="width: 140px; height: 140px; border-radius: 50%; object-fit: cover;">
            <div style="color: #bba14f; font-weight: bold; margin-top: 10px;">
                <div style="font-size: 1.2em;">L - O ❘ مكتبة الطلبة</div>
                <hr style="border-top: 2px solid #bba14f;">
                <div style="font-size: 0.9em; color: #333;">Bibliothèque des Étudiants</div>
                <div style="font-size: 0.8em; color: #666; margin-top: 5px;">~ ERRACHIDIA ~</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("إضافة مواد جديدة")
    selected_dept = st.selectbox("الشعبة:", departments)
    selected_sem = st.selectbox("الفصل:", semesters)
    
    st.subheader("PDF: رفع ملفات المواد")
    uploaded_files = st.file_uploader("اختر عدة ملفات:", type=["pdf"], accept_multiple_files=True)
    
    if st.button("حفظ الملفات"):
        if uploaded_files:
            conn = sqlite3.connect("library.db")
            c = conn.cursor()
            for uf in uploaded_files:
                path = os.path.join("books_files", uf.name)
                c.execute("SELECT id FROM books WHERE title = ? AND dept = ? AND sem = ?", (uf.name, selected_dept, selected_sem))
                if not c.fetchone():
                    with open(path, "wb") as f: f.write(uf.getbuffer())
                    c.execute("INSERT INTO books (title, dept, sem, path) VALUES (?, ?, ?, ?)", (uf.name, selected_dept, selected_sem, path))
            conn.commit(); conn.close(); st.success("تم الحفظ!"); st.rerun()

    st.markdown("---")
    st.subheader("إضافة كتبك الخاصة:")
    private_pdfs = st.file_uploader("اختر كتبك:", type=["pdf"], accept_multiple_files=True)
    
    if st.button("حفظ الكتب الخاصة"):
        if private_pdfs:
            conn = sqlite3.connect("library.db")
            c = conn.cursor()
            for p_pdf in private_pdfs:
                path = os.path.join("books_files", p_pdf.name)
                with open(path, "wb") as f: f.write(p_pdf.getbuffer())
                c.execute("INSERT INTO books (title, dept, sem, path) VALUES (?, ?, ?, ?)", (p_pdf.name, selected_dept, selected_sem, path))
            conn.commit(); conn.close(); st.success("تم الحفظ!"); st.rerun()

# --- التصميم الترحيبي ---
st.markdown("""
    <div class="welcome-box">
        <h2 style="margin: 0; font-family: 'Amiri', serif;">Azul imhdar n imteɣren ❘ مرحبا بطلبة الرشيدية</h2>
        <p style="margin: 15px 0 0; font-size: 1.2em; line-height: 1.6;">
            بوابة معرفية مفتوحة للجميع، تتضمن موارد ومصادر تعليمية متنوعة. تم تصميم هذا المحتوى خصيصاً لدعم طلبة الكلية متعددة التخصصات بالرشيدية في مسيرتهم الأكاديمية. لا تترددوا في الاستفادة منها.<br>
            <br><strong>_FPE Errachidia</strong>
        </p>
    </div>
""", unsafe_allow_html=True)

# --- عرض المكتبة ---
filter_dept = st.selectbox("تصفح حسب الشعبة:", departments)

for sem in semesters:
    with st.expander(f"المواد الخاصة بـ {sem}"):
        conn = sqlite3.connect("library.db")
        c = conn.cursor()
        c.execute("SELECT title, path FROM books WHERE dept = ? AND sem = ?", (filter_dept, sem))
        books = c.fetchall()
        conn.close()
        cols = st.columns(7) 
        for i, book in enumerate(books):
            with cols[i % 7]:
                st.write(f"📖 {book[0][:10]}...")
                with open(book[1], "rb") as f:
                    st.download_button("تحميل", f, file_name=os.path.basename(book[1]), key=f"d_{sem}_{i}")
        for i in range(len(books), 21):
            with cols[i % 7]: st.info("فارغ")

# --- الكتب الإضافية ---
st.markdown("---")
st.subheader("✨ مكتبة المراجع والمصادر الإثرائية ✨")
uploaded_extras = st.file_uploader("اسحب وأفلت ملفات المراجع هنا:", type=["pdf"], accept_multiple_files=True, key="extra_general")

if st.button("حفظ المراجع المختارة"):
    if uploaded_extras:
        conn = sqlite3.connect("library.db")
        c = conn.cursor()
        for up_ex in uploaded_extras:
            f_path = os.path.join("books_files", up_ex.name)
            with open(f_path, "wb") as f: f.write(up_ex.getbuffer())
            c.execute("INSERT INTO extra_books (title, dept, sem, path) VALUES (?, ?, ?, ?)", (up_ex.name, filter_dept, "عام", f_path))
        conn.commit(); conn.close(); st.success("تم إضافة المراجع بنجاح!"); st.rerun()

conn = sqlite3.connect("library.db")
c = conn.cursor()
c.execute("SELECT title FROM extra_books WHERE dept = ?", (filter_dept,))
extra_books = c.fetchall()
conn.close()
for eb in extra_books: st.write(f"📁 {eb[0]}")

# --- التذييل ---
st.markdown("---")
st.markdown("""
    <div style="text-align: center; font-family: sans-serif; color: #333;">
        <div>للمزيد من المساعدة والشرح أو تساؤل تواصل معي، لا تتردد في الضغط على الاسم</div>
        <div style="margin: 5px 0;">
            <a href="https://www.facebook.com/profile.php?id=100093495249631" style="font-weight: bold; color: #007bff; text-decoration: none;">LAHCEN OUKHOUAOU</a>
        </div>
        <div style="font-size: 30px; line-height: 1; background: linear-gradient(to bottom, blue, green, yellow); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">ⵣ</div>
    </div>
""", unsafe_allow_html=True)