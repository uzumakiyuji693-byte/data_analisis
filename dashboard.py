"""
DASHBOARD INTERATIVU (Streamlit)
Uza:  streamlit run dashboard.py
Depois loke iha browser: http://localhost:8501
"""
import pandas as pd
import streamlit as st

from modules import analiza, loader
from modules.config import PROGRAMA_FOKUS
from modules.grafiku import prezensa_programa
from modules.config import DIAK, NATOON, KIIK, MINIMU_DIAK, VALOR_PREZENSA

st.markdown("""
<style>
/* Background*/
.stApp {
    background-image: url('https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/12b0780e-052e-47db-bf98-dfd39fa1b7d0/dg501s8-986febff-d18b-4b12-996a-08b051bc7156.png/v1/fill/w_1280,h_1024/gear_5_luffy_tresaure_cruise_by_soulf2p_dg501s8-fullview.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9MTAyNCIsInBhdGgiOiJcL2ZcLzEyYjA3ODBlLTA1MmUtNDdkYi1iZjk4LWRmZDM5ZmExYjdkMFwvZGc1MDFzOC05ODZmZWJmZi1kMThiLTRiMTItOTk2YS0wOGIwNTFiYzcxNTYucG5nIiwid2lkdGgiOiI8PTEyODAifV1dLCJhdWQiOlsidXJuOnNlcnZpY2U6aW1hZ2Uub3BlcmF0aW9ucyJdfQ.XbdjdKgd52BSfwISOgJfPgFyD3zr5n4P2PmRXZD2ynA');
    background-size: 60%;
    background-position: top right;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

/*  */
.main .block-container {
    background-color: rgba(255, 255, 255, 0.85);
    padding: 2rem;
    border-radius: 1rem;
}

/* efek transparan */
.stSidebar {
    background-color: rgba(255, 255, 255, 0.9);
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Prezensa Kursu FDSL", layout="wide")
st.title("Dashboard Prezensa – Klase Python & Cyber Security")
st.caption("Fokus: partisipante programa " + " & ".join(PROGRAMA_FOKUS) + " de'it")


@st.cache_data
def foti_dadus(file_bytes=None):
    """Lee dadus husi file upload ka husi folder dataset/."""
    _, dadus = loader.lee_hotu(file_bytes)
    return analiza.analiza_hotu(dadus)


# ---- Barra lateral ----
st.sidebar.header("Dadus")
upload = st.sidebar.file_uploader("Upload Excel foun (opsional)", type="xlsx")
rezultadu = foti_dadus(upload.getvalue() if upload else None)
if not rezultadu:
    st.error("La iha sheet atendénsia ne'ebé bele lee.")
    st.stop()

klase = list(rezultadu)[0] if len(rezultadu) == 1 else st.sidebar.selectbox("Hili klase", list(rezultadu))
r = rezultadu[klase]
# Verifika se dadus iha konteidu válidu
if "erro" in r:
    st.error(f"❌ Erro iha klase {klase}: {r['erro']}")
    st.stop()

df = r.get("df")
kol_s = r.get("kol_s", [])
sor = r.get("sorumutu", [])
rez = r.get("rezumu", {})

if df is None:
    st.error("❌ La iha dadus válidu. Verifika file Excel o-nia.")
    st.stop()

programa_hili = st.sidebar.multiselect("Filtru programa", sorted(df["Programa_Grupu"].unique()),
                                       default=sorted(df["Programa_Grupu"].unique()))
kategoria_hili = st.sidebar.multiselect("Filtru kategoria", [DIAK, NATOON, KIIK],
                                        default=[DIAK, NATOON, KIIK])
buka = st.sidebar.text_input("Buka naran")

# ---- Kartaun klase ----
st.subheader(klase)
c1, c2, c3, c6, c4, c5 = st.columns(6)
c6.metric("Média (rejistu de'it)", f"{rez['Media_Rejistu_%']}%")
c1.metric("Partisipante", rez["Partisipante"])
c2.metric("Sorumutu", rez["Sorumutu"])
c3.metric("Média prezensa", f"{rez['Media_Prezensa_%']}%")
c4.metric(f"Di'ak (≥{MINIMU_DIAK}%)", rez[DIAK])
c5.metric("Ki'ik (<50%)", rez[KIIK])

# ---- Grafiku ----
g1, g2 = st.columns(2)
with g1:
    st.markdown("**Prezensa kada sorumutu**")
    st.bar_chart(sor.set_index("Sorumutu")[["Prezensa", "LaPrezensa", "La_Rejistu"]],
                 color=["#2e9e5b", "#d64545", "#c9ced6"])
with g2:
    st.markdown("**% prezensa kada partisipante**")
    st.bar_chart(df.set_index("Naran")["Persentajen"], horizontal=True, color="#2e6bb0")

# ---- Tabela detallu ----
st.markdown("**Detallu partisipante** (P = Prezensa, LP = La prezensa, – = La rejistu)")
tab = df[df["Kategoria"].isin(kategoria_hili) & df["Programa_Grupu"].isin(programa_hili)]
if buka:
    tab = tab[tab["Naran"].str.contains(buka, case=False, na=False)]
tab = tab.copy()
for k in kol_s:
    tab[k] = tab[k].map(lambda v: "–" if pd.isna(v) else ("P" if v == 5 else "LP"))
kolunas = ["Naran", "Programa_Grupu"] + kol_s + ["Prezensa", "LaPrezensa", "La_Rejistu", "Persentajen", "Kategoria"]
st.dataframe(
    tab[kolunas], hide_index=True, width="stretch",
    column_config={"Persentajen": st.column_config.ProgressColumn(
        "% Prezensa", min_value=0, max_value=100, format="%.1f%%")},
)

# ---- Programa ----
st.markdown("**Prezensa tuir programa**")
st.dataframe(r["programa"], hide_index=True, width="stretch")

st.markdown("**Python vs Cyber Security – % prezensa kada sorumutu**")
st.line_chart(prezensa_programa(df, kol_s))

# ---- Akompañamentu ----
ak = r["akompanamentu"]
st.markdown(f"**Partisipante ne'ebé presiza akompañamentu ({len(ak)})** — Ki'ik ka la prezensa sorumutu rua ikus")
st.dataframe(ak, hide_index=True, width="stretch")
st.download_button("Download lista akompañamentu (CSV)", ak.to_csv(index=False).encode("utf-8"),
                   "lista_akompanamentu.csv", "text/csv")

mamuk = int((sor["La_Rejistu"] > len(df) / 2).sum())
if mamuk:
    st.info(f"{mamuk} sorumutu iha rejistu mamuk liu metade — kompleta lista atendénsia atu rezultadu loos liu.")

if r["duplikadu"]:
    st.warning("Naran duplikadu (kombina ona): " + ", ".join(r["duplikadu"]))

st.caption("% prezensa = sorumutu prezensa ÷ total sorumutu ne'ebé la'o × 100. "
           "Rejistu mamuk la konta hanesan prezensa.")
