import pandas as pd
from .config import DIAK, NATOON, KIIK, MINIMU_DIAK

def analiza_hotu(dadus):
    rezultadu = {}
    
    for naran_folha, df in dadus.items():
        # Langsung baca semua baris, cari yang ada namanya
        dados_bersih = []
        
        for _, row in df.iterrows():
            # Cari nilai yang kelihatan seperti nama orang (bukan angka/kosong)
            valores = list(row.values)
            nama = None
            valores_sesi = []
            
            for v in valores:
                if isinstance(v, str) and v.strip() and not v.replace(" ", "").isdigit():
                    if nama is None:
                        nama = v.strip()
                elif isinstance(v, (int, float)) and pd.notna(v):
                    valores_sesi.append(int(v))
            
            if nama and len(valores_sesi) >= 1:
                baris = {"Naran": nama}
                for i, val in enumerate(valores_sesi, 1):
                    baris[f"Sorumutu_{i}"] = val
                dados_bersih.append(baris)
        
        if not dados_bersih:
            rezultadu[naran_folha] = {"erro": "La iha dadus partisipante ne'ebé válidu"}
            continue
        
        df = pd.DataFrame(dados_bersih)
        kol_sorumutu = [c for c in df.columns if c.startswith("Sorumutu_")]
        
        df["Programa_Grupu"] = "Python & Cyber Security"
        
        df["Prezensa"] = df[kol_sorumutu].apply(lambda x: (x == 5).sum(), axis=1)
        df["LaPrezensa"] = df[kol_sorumutu].apply(lambda x: (x == 0).sum(), axis=1)
        df["La_Rejistu"] = df[kol_sorumutu].isna().sum(axis=1)
        
        df["Total_Rejistu"] = df["Prezensa"] + df["LaPrezensa"]
        df["Persentajen"] = df.apply(
            lambda linha: round((linha["Prezensa"] / linha["Total_Rejistu"]) * 100, 1)
            if linha["Total_Rejistu"] > 0 else 0, axis=1
        )
        
        def kategoria(pct):
            if pct >= MINIMU_DIAK: return DIAK
            elif pct >= 50: return NATOON
            else: return KIIK
        df["Kategoria"] = df["Persentajen"].apply(kategoria)
        
        sor_dados = []
        for kol in kol_sorumutu:
            p = (df[kol] == 5).sum()
            lp = (df[kol] == 0).sum()
            lr = df[kol].isna().sum()
            sor_dados.append({"Sorumutu": kol.replace("_", " "), "Prezensa": p, "LaPrezensa": lp, "La_Rejistu": lr})
        sor = pd.DataFrame(sor_dados)
        
        rezumu = {
            "Partisipante": len(df),
            "Sorumutu": len(kol_sorumutu),
            "Media_Prezensa_%": round(df["Persentajen"].mean(), 1),
            "Media_Rejistu_%": round(100 - ((df["La_Rejistu"].sum() / 
                (len(df)*len(kol_sorumutu)))*100), 1) if len(kol_sorumutu)>0 else 0,
            DIAK: len(df[df["Kategoria"]==DIAK]),
            NATOON: len(df[df["Kategoria"]==NATOON]),
            KIIK: len(df[df["Kategoria"]==KIIK]),
        }
        
        duplikadu = df[df.duplicated(subset=["Naran"], keep=False)]["Naran"].unique().tolist()
        akompa = df[df["Persentajen"] < 50][["Naran", "Programa_Grupu", "Persentajen", "Kategoria"]].copy()
        akompa.columns = ["Naran", "Programa_Grupu", "% Prezensa", "Kategoria"]
        
        programa = df.groupby("Programa_Grupu")["Persentajen"].mean().reset_index()
        programa.columns = ["Programa_Grupu", "Media_Prezensa_%"]
        
        rezultadu[naran_folha] = {
            "df": df,
            "kol_s": kol_sorumutu,
            "sorumutu": sor,
            "rezumu": rezumu,
            "programa": programa,
            "akompanamentu": akompa,
            "duplikadu": duplikadu,
        }
    
    return rezultadu