"""Cenevre sağlık sigortası primleri: Streamlit paneli (FR / TR).  Çalıştırma: streamlit run app/app.py"""
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
import utils as U  # noqa: E402

st.set_page_config(page_title="Primes LAMal GE", page_icon="📊", layout="wide")
df = U.veri_yukle()

lang = st.sidebar.radio("Langue / Dil", ["fr", "tr"], format_func=lambda x: {"fr": "Français", "tr": "Türkçe"}[x], horizontal=True)
t = U.T[lang]
i = 0 if lang == "fr" else 1

st.title(t["title"])
st.markdown(t["intro"])

# ---- filtreler
st.sidebar.header(t["filters"])
yillar = sorted(df.yil.unique())
yil = st.sidebar.selectbox(t["year"], yillar[::-1])
yas = st.sidebar.selectbox(t["age"], list(U.YAS), format_func=lambda k: U.YAS[k][i])
kaza = st.sidebar.radio(t["accident"], [True, False], format_func=lambda v: t["acc_yes"] if v else t["acc_no"], horizontal=True)

base = df[(df.yas_sinifi == yas) & (df.kaza_dahil == kaza)]
cur = base[base.yil == yil]
franchiseler = sorted(cur.franchise.unique())
varsayilan = 300 if 300 in franchiseler else franchiseler[0]
fr = st.sidebar.selectbox(t["franchise"], franchiseler, index=franchiseler.index(varsayilan)) if franchiseler else None

modeller = sorted(cur.model.unique(), key=lambda m: (m != "standart", m))
st.sidebar.caption(t["model_note_new"] if yil >= 2027 else t["model_note_old"])
secili_model = st.sidebar.multiselect(t["model"], modeller, default=modeller, format_func=lambda k: U.MODEL[k][i])
sirketler = sorted(cur.sirket.unique())
secili_sirket = st.sidebar.multiselect(t["insurers"], sirketler, default=sirketler)

flt = (base.model.isin(secili_model)) & (base.sirket.isin(secili_sirket))
sel = base[flt & (base.yil == yil) & (base.franchise == fr)]

if sel.empty:
    st.warning(t["no_data"])
else:
    # ---- özet kutuları
    ucuz, pahali = sel.loc[sel.prim_chf_ay.idxmin()], sel.loc[sel.prim_chf_ay.idxmax()]
    c1, c2, c3 = st.columns(3)
    c1.metric(t["cheapest"], f"{ucuz.prim_chf_ay:.1f} {t['per_month']}", f"{ucuz.sirket} · {ucuz.tarife_adi}", delta_color="off")
    c2.metric(t["average"], f"{sel.prim_chf_ay.mean():.1f} {t['per_month']}", t["offers"].format(n=len(sel)), delta_color="off")
    c3.metric(t["priciest"], f"{pahali.prim_chf_ay:.1f} {t['per_month']}", f"{pahali.sirket} · {pahali.tarife_adi}", delta_color="off")

    # ---- tablo
    st.subheader(t["table"])
    tablo = (sel.sort_values("prim_chf_ay")[["sirket", "tarife_adi", "model", "prim_chf_ay"]]
             .assign(model=lambda d: d.model.map(lambda k: U.MODEL[k][i]))
             .rename(columns={"sirket": t["col_insurer"], "tarife_adi": t["col_tariff"], "model": t["col_model"], "prim_chf_ay": t["col_premium"]}))
    st.dataframe(tablo, hide_index=True, width="stretch")
    st.download_button(t["download"], tablo.to_csv(index=False).encode("utf-8"), file_name=f"primes_ge_{yil}.csv", mime="text/csv")

    # ---- grafikler
    st.subheader(t["chart_insurer"])
    en_ucuz = sel.sort_values("prim_chf_ay").drop_duplicates("sirket")
    fig = px.bar(en_ucuz, x="prim_chf_ay", y="sirket", orientation="h", color="model",
                 labels={"prim_chf_ay": t["y_premium"], "sirket": "", "model": t["col_model"]},
                 hover_data=["tarife_adi"])
    fig.update_layout(yaxis={"categoryorder": "total descending"}, height=max(350, 26 * len(en_ucuz)), legend_title_text="")
    st.plotly_chart(fig, width="stretch")

    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader(t["chart_trend"])
        tr = base[flt & (base.franchise == fr)].groupby("yil").prim_chf_ay.agg(["mean", "min", "max"]).reset_index()
        f2 = go.Figure()
        f2.add_trace(go.Scatter(x=tr.yil, y=tr["max"], line=dict(width=0), showlegend=False, hoverinfo="skip"))
        f2.add_trace(go.Scatter(x=tr.yil, y=tr["min"], fill="tonexty", line=dict(width=0), name=t["range"], fillcolor="rgba(31,95,168,.18)"))
        f2.add_trace(go.Scatter(x=tr.yil, y=tr["mean"], mode="lines+markers", name=t["mean"], line=dict(color="#c0392b", width=3)))
        f2.update_layout(xaxis_title=t["x_year"], yaxis_title=t["y_premium"], xaxis=dict(dtick=1), legend=dict(orientation="h", y=-0.25))
        st.plotly_chart(f2, width="stretch")
    with col_b:
        st.subheader(t["chart_fr"])
        fe = cur[cur.model.isin(secili_model) & cur.sirket.isin(secili_sirket)].groupby("franchise").prim_chf_ay.mean().reset_index()
        f3 = px.line(fe, x="franchise", y="prim_chf_ay", markers=True, labels={"franchise": t["x_fr"], "prim_chf_ay": t["y_premium"]})
        f3.update_traces(line_color="#1f5fa8")
        st.plotly_chart(f3, width="stretch")

    # ---- hesaplayıcı
    st.subheader(t["calc"])
    ort = cur[cur.model.isin(secili_model) & cur.sirket.isin(secili_sirket)].groupby("franchise").prim_chf_ay.mean()
    if len(ort) < 2:
        st.info(t["calc_need"])
    else:
        k1, k2 = st.columns(2)
        f_lo = k1.selectbox(t["from"], list(ort.index), index=0, key="f_lo")
        f_hi = k2.selectbox(t["to"], list(ort.index), index=len(ort) - 1, key="f_hi")
        lo, hi = sorted([f_lo, f_hi])
        if lo == hi:
            st.info(t["calc_need"])
        else:
            tavan = U.katilim_tavani(yas)
            tasarruf = 12 * (ort[lo] - ort[hi])
            risk = (hi - lo)
            be = U.basabas(ort[lo], lo, ort[hi], hi, tavan)
            m1, m2, m3 = st.columns(3)
            m1.metric(t["saving"], f"{tasarruf:,.0f} CHF")
            m2.metric(t["extra_risk"], f"{risk:,.0f} CHF")
            m3.metric(t["breakeven"], f"{be:,.0f} CHF" if be is not None else "–")
            st.write(t["be_text"].format(c=f"{be:,.0f}", hi=hi, lo=lo) if be is not None else t["be_none"])
            st.caption(t["assump"].format(cap=tavan))

# ---- alt bilgi
st.divider()
st.warning(f"**{t['warn_title']}** · {t['disclaimer']}")
st.caption(t["source"])
st.caption(t["coverage"].format(y0=int(df.yil.min()), y1=int(df.yil.max()), upd=U.VERI_GUNCELLEME))
