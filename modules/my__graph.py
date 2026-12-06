import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_style("whitegrid")

def my_graphic_hotu(rezultadu):
    pasta = "output/grafiku"
    os.makedirs(pasta, exist_ok=True)
    imajen = []
    
    for klase, r in rezultadu.items():
        if "erro" in r:
            continue
        
        z = r["rezumu"]
        nomes = ["Prezente", "La Prezente"]
        valores = [z["Sorumutu"], z["La_Prezensa"]]
        kor = ["#2E86AB", "#A23B72"]
        
        # Grafiku 1: Bara
        plt.figure(figsize=(6, 5))
        sns.barplot(x=nomes, y=valores, palette=kor)
        plt.title(f"Prezensa: {klase}", fontsize=12)
        plt.ylabel("Jumlah Estudante")
        caminho = os.path.join(pasta, f"{klase}_barras.png")
        plt.tight_layout()
        plt.savefig(caminho, dpi=300)
        plt.close()
        imajen.append(caminho)
        
        # Grafiku 2: Sirkulu
        plt.figure(figsize=(5, 5))
        plt.pie(valores, labels=nomes, colors=kor, autopct="%1.1f%%", startangle=90)
        plt.title(f"Prezensa %: {klase}", fontsize=12)
        caminho = os.path.join(pasta, f"{klase}_sirkulu.png")
        plt.tight_layout()
        plt.savefig(caminho, dpi=300)
        plt.close()
        imajen.append(caminho)
    
    return imajen