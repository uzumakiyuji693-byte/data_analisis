import pandas as pd

def prezensa_programa(df, kol_s):
    """Prepara dadus ba gráfiku linha: Python vs Cyber Security"""
    dados_grafiku = []
    
    for sorumutu in kol_s:
        for programa in df["Programa_Grupu"].unique():
            sub = df[df["Programa_Grupu"] == programa]
            total_rejistu = sub[sorumutu].notna().sum()
            prezente = len(sub[sub[sorumutu] == "Prezente"])
            pct = round((prezente / total_rejistu) * 100, 1) if total_rejistu > 0 else 0
            dados_grafiku.append({
                "Sorumutu": sorumutu,
                "Programa": programa,
                "% Prezensa": pct
            })
    
    res = pd.DataFrame(dados_grafiku).pivot(index="Sorumutu", columns="Programa", values="% Prezensa").reset_index()
    return res