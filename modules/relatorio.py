import pandas as pd
import os

def kria_html(file_xlsx, rezultadu):
    pasta = "output"
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, "relatoriu.html")
    
    konteudu = f"""
    <html><body style="font-family:Arial; max-width:800px; margin:0 auto; padding:20px;">
    <h1 style="color:#2E86AB;">RELATÓRIU ANÁLIZA PREZENSA</h1>
    <p><strong>Ficheiru:</strong> {file_xlsx}</p>
    <hr>
    """
    
    for klase, r in rezultadu.items():
        if "erro" in r:
            konteudu += f"<p>❌ {klase}: {r['erro']}</p><hr>"
            continue
        
        z = r["rezumu"]
        konteudu += f"""
        <h2>{klase}</h2>
        <ul>
            <li>Total Estudante: <strong>{z['Partisipante']}</strong></li>
            <li>Prezente: <strong>{z['Sorumutu']}</strong></li>
            <li>La Prezente: <strong>{z['La_Prezensa']}</strong></li>
            <li>Porcentagem Prezensa: <strong>{z['Media_Prezensa_%']}%</strong></li>
        </ul>
        """
        if r.get("duplikadu"):
            konteudu += f"<p style='color:orange;'>⚠️ Naran Duplikadu: {', '.join(r['duplikadu'])}</p>"
        konteudu += "<hr>"
    
    konteudu += "<p>✅ Relatóriu kria ho programa Python Dola</p></body></html>"
    
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(konteudu)
    
    return caminho


def kria_excel(rezultadu):
    pasta = "output"
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, "rezultadu_analiza.xlsx")
    
    with pd.ExcelWriter(caminho) as escritor:
        dadus_rezumu = []
        for klase, r in rezultadu.items():
            if "erro" not in r:
                linha = {"Klase": klase, **r["rezumu"]}
                if r.get("duplikadu"):
                    linha["Naran_Duplikadu"] = ", ".join(r["duplikadu"])
                dadus_rezumu.append(linha)
        
        df_rezumu = pd.DataFrame(dadus_rezumu)
        df_rezumu.to_excel(escritor, sheet_name="Rezumu", index=False)
    
    return caminho