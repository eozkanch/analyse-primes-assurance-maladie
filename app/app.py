"""Cenevre sağlık sigortası primleri: Streamlit paneli (FR / TR).  Çalıştırma: streamlit run app/app.py"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
import utils as U  # noqa: E402

st.set_page_config(page_title="Primes LAMal GE", page_icon="📊", layout="wide", initial_sidebar_state="auto")
df = U.veri_yukle()
qp = st.query_params
PLOT = dict(template="plotly_white", font=dict(size=13), margin=dict(l=10, r=10, t=30, b=10))


# ---------------------------------------------------------------- yardımcılar
def ilk_deger(key, secenekler, varsayilan, cast=str):
    """Widget'ın ilk değeri: geçerliyse URL parametresi, değilse varsayılan."""
    if key in st.session_state:
        return
    v = qp.get(key)
    try:
        v = cast(v) if v is not None else None
    except ValueError:
        v = None
    st.session_state[key] = v if v in secenekler else varsayilan


def gecerli_tut(key, secenekler, varsayilan):
    if st.session_state.get(key) not in secenekler:
        st.session_state[key] = varsayilan


def coklu_senkron(key, secenekler):
    """Seçenek listesi değişince (ör. yıl) hepsini seç; aksi halde geçersizleri ele."""
    imza = f"_{key}_opts"
    if st.session_state.get(imza) != tuple(secenekler):
        st.session_state[key] = list(secenekler)
        st.session_state[imza] = tuple(secenekler)
    else:
        st.session_state[key] = [v for v in st.session_state[key] if v in secenekler]


def sifirla():
    for k in ["yil", "yas", "kaza", "fr", "modeller", "sirketler", "_modeller_opts", "_sirketler_opts"]:
        st.session_state.pop(k, None)
    for k in list(qp.keys()):
        if k != "lang":
            del qp[k]


# ---------------------------------------------------------------- dil
ilk_deger("lang", ["fr", "tr"], "fr")
lang = st.sidebar.radio("Langue / Dil", ["fr", "tr"], key="lang", horizontal=True,
                        format_func=lambda x: {"fr": "Français", "tr": "Türkçe"}[x])
t = U.T[lang]
i = 0 if lang == "fr" else 1

# ---------------------------------------------------------------- filtreler (kenar çubuğu)
st.sidebar.header(t["filters"])
yillar = sorted(df.yil.unique())[::-1]
ilk_deger("yil", yillar, yillar[0], int)
yil = st.sidebar.selectbox(t["year"], yillar, key="yil")
ilk_deger("yas", list(U.YAS), "yetiskin")
yas = st.sidebar.selectbox(t["age"], list(U.YAS), key="yas", format_func=lambda k: U.YAS[k][i], help=t["help_age"])
ilk_deger("kaza", [True, False], True, lambda v: v in ("1", "True", "true"))
kaza = st.sidebar.radio(t["accident"], [True, False], key="kaza", horizontal=True, help=t["help_acc"],
                        format_func=lambda v: t["acc_yes"] if v else t["acc_no"])

base = df[(df.yas_sinifi == yas) & (df.kaza_dahil == kaza)]
cur = base[base.yil == yil]
franchiseler = sorted(cur.franchise.unique())
if franchiseler:
    ilk_deger("fr", franchiseler, 300 if 300 in franchiseler else franchiseler[0], int)
    gecerli_tut("fr", franchiseler, 300 if 300 in franchiseler else franchiseler[0])
    fr = st.sidebar.selectbox(t["franchise"], franchiseler, key="fr", help=t["help_fr"])
else:
    fr = None

modeller = sorted(cur.model.unique(), key=lambda m: (m != "standart", m))
st.sidebar.caption(t["model_note_new"] if yil >= 2027 else t["model_note_old"])
coklu_senkron("modeller", modeller)
secili_model = st.sidebar.multiselect(t["model"], modeller, key="modeller", format_func=lambda k: U.MODEL[k][i], help=t["help_model"])
sirketler = sorted(cur.sirket.unique())
coklu_senkron("sirketler", sirketler)
secili_sirket = st.sidebar.multiselect(t["insurers"], sirketler, key="sirketler", help=t["help_insurers"])
st.sidebar.button(t["reset"], on_click=sifirla, width="stretch")

# seçimi URL'ye yaz (link paylaşılınca aynı görünüm açılır)
qp.update({"lang": lang, "yil": str(yil), "yas": yas, "kaza": "1" if kaza else "0", **({"fr": str(fr)} if fr is not None else {})})

# ---------------------------------------------------------------- başlık
st.title(t["title"])
st.markdown(f"**{t['tagline']}**  \n{t['intro']}")

flt = base.model.isin(secili_model) & base.sirket.isin(secili_sirket)
sel = base[flt & (base.yil == yil) & (base.franchise == fr)] if fr is not None else base.iloc[0:0]

if sel.empty:
    st.warning(t["no_data"])
else:
    ucuz, pahali = sel.loc[sel.prim_chf_ay.idxmin()], sel.loc[sel.prim_chf_ay.idxmax()]
    model_ad = lambda k: U.MODEL[k][i]

    # ---- özet kutuları (önce özet)
    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        c1.metric(t["cheapest"], f"CHF {U.chf(ucuz.prim_chf_ay, 1)}", help=t["per_month"])
        c1.caption(f"{ucuz.sirket} · {ucuz.tarife_adi}" + (f" · {t['share_of'].format(p=U.pay_metni(ucuz.pay_ge_yuzde, lang))}" if pd.notna(ucuz.pay_ge_yuzde) else ""))
        c2.metric(t["average"], f"CHF {U.chf(sel.prim_chf_ay.mean(), 1)}", help=t["per_month"])
        c2.caption(t["offers"].format(n=len(sel)))
        c3.metric(t["priciest"], f"CHF {U.chf(pahali.prim_chf_ay, 1)}", help=t["per_month"])
        c3.caption(f"{pahali.sirket} · {pahali.tarife_adi}" + (f" · {t['share_of'].format(p=U.pay_metni(pahali.pay_ge_yuzde, lang))}" if pd.notna(pahali.pay_ge_yuzde) else ""))

    tab1, tab2, tab3, tab4, tab5 = st.tabs([t["tab_overview"], t["tab_insurers"], t["tab_trend"], t["tab_franchise"], t["tab_method"]])

    # ---- 1) genel görünüm: tablo
    with tab1:
        st.subheader(t["table"])
        tablo = (sel.sort_values("prim_chf_ay")[["sirket", "tarife_adi", "model", "prim_chf_ay", "pay_ge_yuzde"]]
                 .assign(model=lambda d: d.model.map(model_ad))
                 .rename(columns={"sirket": t["col_insurer"], "tarife_adi": t["col_tariff"], "model": t["col_model"], "prim_chf_ay": t["col_premium"], "pay_ge_yuzde": t["col_share"]}))
        st.dataframe(
            tablo, hide_index=True, width="stretch",
            column_config={t["col_premium"]: st.column_config.ProgressColumn(
                t["col_premium"], format="CHF %.2f", min_value=0.0, max_value=float(base.prim_chf_ay.max())),
                           t["col_share"]: st.column_config.NumberColumn(t["col_share"], format="%.1f %%")})
        st.caption(t["share_note"])
        st.download_button(t["download"], tablo.to_csv(index=False).encode("utf-8"), file_name=f"primes_ge_{yil}.csv", mime="text/csv")

    # ---- 2) şirketler: çubuk + ısı haritası
    with tab2:
        st.subheader(t["chart_insurer"])
        en_ucuz = sel.sort_values("prim_chf_ay").drop_duplicates("sirket").copy()
        en_ucuz["model_ad"] = en_ucuz.model.map(model_ad)
        en_ucuz["renk"] = np.where(en_ucuz.prim_chf_ay == en_ucuz.prim_chf_ay.min(), t["legend_cheapest"], t["legend_others"])
        fig = px.bar(en_ucuz, x="prim_chf_ay", y="sirket", orientation="h", color="renk",
                     color_discrete_map={t["legend_cheapest"]: U.ACCENT, t["legend_others"]: U.NEUTRAL},
                     custom_data=["tarife_adi", "model_ad", "pay_ge_yuzde"], labels={"prim_chf_ay": t["y_premium"], "sirket": "", "renk": ""})
        fig.update_traces(hovertemplate="<b>%{y}</b><br>%{x:.1f} " + t["hover_premium"] + "<br>%{customdata[0]} · %{customdata[1]}<br>" + t["col_share"] + ": %{customdata[2]:.1f}<extra></extra>")
        fig.update_layout(**PLOT, yaxis={"categoryorder": "total descending"}, xaxis=dict(rangemode="tozero"),
                          height=max(380, 28 * len(en_ucuz) + 80), legend=dict(orientation="h", y=1.08, x=0))
        st.plotly_chart(fig, width="stretch")
        st.markdown(t["c_insurer"].format(d=U.chf(pahali.prim_chf_ay - ucuz.prim_chf_ay), y=U.chf(12 * (pahali.prim_chf_ay - ucuz.prim_chf_ay))))

        # gerçek yaşamda kaç kişiyi ilgilendiriyor? (pazar payı)
        payli = en_ucuz.dropna(subset=["pay_ge_yuzde"])
        if len(payli) >= 4:
            b4 = payli.nlargest(4, "pay_ge_yuzde")
            kucuk = payli[payli.pay_ge_yuzde < 1].pay_ge_yuzde.sum()
            fark = b4.prim_chf_ay.max() - b4.prim_chf_ay.min()
            st.markdown(t["c_market"].format(s=b4.pay_ge_yuzde.sum(), d=U.chf(fark), y=U.chf(12 * fark), sm=kucuk))

        st.subheader(t["heat_title"])
        hm = (cur[cur.model.isin(secili_model) & cur.sirket.isin(secili_sirket)]
              .groupby(["sirket", "franchise"]).prim_chf_ay.min().unstack())
        if hm.shape[1] >= 2:
            hm = hm.sort_values(hm.columns[0] if fr not in hm.columns else fr)
            fh = px.imshow(hm, text_auto=".0f", aspect="auto", color_continuous_scale="Blues",
                           labels=dict(x=t["x_fr"], y="", color=t["y_premium"]))
            fh.update_layout(**PLOT, height=max(380, 26 * len(hm) + 90), coloraxis_showscale=False)
            st.plotly_chart(fh, width="stretch")
        else:
            st.info(t["heat_none"])

    # ---- 3) yıllık trend
    with tab3:
        st.subheader(t["chart_trend"])
        # Yıllar arası tutarlılık için yalnızca standart model (model sınıflandırması 2027'de değişti; standart tek ortak kategori)
        tr = base[(base.model == "standart") & base.sirket.isin(secili_sirket) & (base.franchise == fr)].groupby("yil").prim_chf_ay.agg(["mean", "min", "max"]).reset_index()
        f2 = go.Figure()
        f2.add_trace(go.Scatter(x=tr.yil, y=tr["max"], mode="lines", line=dict(width=0), showlegend=False, hoverinfo="skip"))
        f2.add_trace(go.Scatter(x=tr.yil, y=tr["min"], mode="lines", fill="tonexty", line=dict(width=0), name=t["range"], fillcolor="rgba(91,124,153,.25)",
                                hovertemplate="min %{y:.1f}<extra></extra>"))
        f2.add_trace(go.Scatter(x=tr.yil, y=tr["mean"], mode="lines+markers", name=t["mean"], line=dict(color=U.ACCENT, width=3),
                                hovertemplate="%{x}: %{y:.1f} " + t["hover_premium"] + "<extra></extra>"))
        f2.update_layout(**PLOT, xaxis=dict(title=t["x_year"], dtick=1), yaxis=dict(title=t["y_premium"]), height=420,
                         legend=dict(orientation="h", y=-0.2))
        st.plotly_chart(f2, width="stretch")
        st.caption(t["trend_note"])
        if len(tr) >= 2:
            a, b = tr["mean"].iloc[0], tr["mean"].iloc[-1]
            st.markdown(t["c_trend"].format(a=U.chf(a), b=U.chf(b), y0=int(tr.yil.iloc[0]), y1=int(tr.yil.iloc[-1]), p=(b / a - 1) * 100))

    # ---- 4) franchise etkisi + hesaplayıcı
    with tab4:
        st.subheader(t["chart_fr"])
        ort = cur[cur.model.isin(secili_model) & cur.sirket.isin(secili_sirket)].groupby("franchise").prim_chf_ay.mean()
        if len(ort) >= 2:
            f3 = px.line(ort.reset_index(), x="franchise", y="prim_chf_ay", markers=True, labels={"franchise": t["x_fr"], "prim_chf_ay": t["y_premium"]})
            f3.update_traces(line_color=U.NEUTRAL, hovertemplate="%{x} CHF: %{y:.1f} " + t["hover_premium"] + "<extra></extra>")
            f3.update_layout(**PLOT, height=360, xaxis=dict(type="category"))
            st.plotly_chart(f3, width="stretch")
            lo_, hi_ = ort.index.min(), ort.index.max()
            st.markdown(t["c_franchise"].format(lo=lo_, hi=hi_, p=(1 - ort[hi_] / ort[lo_]) * 100, d=U.chf(ort[lo_] - ort[hi_])))

        st.subheader(t["calc"])
        if len(ort) < 2:
            st.info(t["calc_need"])
        else:
            tavan = U.katilim_tavani(yas)
            harcama = st.number_input(t["spend"], min_value=0, max_value=50000, value=1000, step=100, help=t["spend_help"])
            maliyet = pd.DataFrame({
                t["col_fr"]: ort.index,
                t["col_prem_y"]: 12 * ort.values,
                t["col_oop"]: [float(np.minimum(harcama, f) + np.minimum(0.10 * max(harcama - f, 0), tavan)) for f in ort.index],
            })
            maliyet[t["col_total"]] = maliyet[t["col_prem_y"]] + maliyet[t["col_oop"]]
            en_iyi = maliyet.loc[maliyet[t["col_total"]].idxmin()]
            st.success(t["best"].format(s=U.chf(harcama), f=int(en_iyi[t["col_fr"]]), t=U.chf(en_iyi[t["col_total"]])))
            st.dataframe(maliyet.sort_values(t["col_fr"]), hide_index=True, width="stretch",
                         column_config={c: st.column_config.NumberColumn(c, format="CHF %.0f") for c in maliyet.columns[1:]})
            st.caption(f"{t['assump'].format(cap=tavan)} {t['estimate']}")

            st.markdown(f"**{t['from']} / {t['to']}**")
            k1, k2 = st.columns(2)
            f_lo = k1.selectbox(t["from"], list(ort.index), index=0, key="f_lo")
            f_hi = k2.selectbox(t["to"], list(ort.index), index=len(ort) - 1, key="f_hi")
            lo, hi = sorted([f_lo, f_hi])
            if lo != hi:
                be = U.basabas(ort[lo], lo, ort[hi], hi, tavan)
                m1, m2, m3 = st.columns(3)
                m1.metric(t["saving"], f"CHF {U.chf(12 * (ort[lo] - ort[hi]))}")
                m2.metric(t["extra_risk"], f"CHF {U.chf(hi - lo)}")
                m3.metric(t["breakeven"], f"CHF {U.chf(be)}" if be is not None else "–")
                st.write(t["be_text"].format(c=U.chf(be), hi=hi, lo=lo) if be is not None else t["be_none"])

    # ---- 5) yöntem ve hakkında
    with tab5:
        st.subheader(t["method_title"])
        st.markdown(t["method_md"])
        st.subheader(t["about_title"])
        st.markdown(t["about_md"].format(gh=U.GITHUB))
        st.caption(t["first_load"])

# ---------------------------------------------------------------- alt bilgi (her durumda görünür)
st.divider()
st.warning(f"**{t['warn_title']}** · {t['disclaimer']}")
st.caption(t["source"])
st.caption(t["coverage"].format(y0=int(df.yil.min()), y1=int(df.yil.max()), upd=U.VERI_GUNCELLEME))
