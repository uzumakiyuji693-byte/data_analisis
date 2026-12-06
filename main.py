#! /usr/bin/env python3
"""
PROJEKTU: Analiza Prezensa Klase Python & Cyber Security

Pasu 1: Lee Excel iha pasta dataset/
Pasu 2: Kalkula prezensa no estatístika
Pasu 3: Kria gráfiku PNG iha output/grafiku/
Pasu 4: Kria relatóriu HTML no Excel

Uza: python main.py
"""

# Konfirmasaun: buat folder sira seidauk iha
import os
os.makedirs("dataset", exist_ok=True)
os.makedirs("output/grafiku", exist_ok=True)

# Import módulus
from modules import analiza, my_graph, loader, relatoriu


def play():
    print("=" * 60)
    print(" ANALIZA PREZENSA - KLASE PYTHON & CYBER SECURITY")
    print("=" * 60)

    # === PASU 1: LEE DADUS ===
    file_xlsx, dadus = loader.lee_hotu()
    print(f"[1] Lee file : {file_xlsx}")
    
    if not dadus:
        raise SystemExit("❌ ERRO: La iha dadus ne'ebé bele lee. Verifika pasta dataset/")

    # === PASU 2: ANALIZA DADUS ===
    rezultadu = analiza.analiza_hotu(dadus)
    print("[2] Rezultadu:")
    
    for klase, r in rezultadu.items():
        z = r["rezumu"]
        print(f"  - {klase:30s} | {z['Partisipante']:>3} partisipante | "
              f"{z['Sorumutu']} sorumutu | média {z['Media_Prezensa_%']}%")
        
        if r.get("duplikadu"):
            print(f"    ⚠️  Naran duplikadu: {', '.join(r['duplikadu'])}")

    # === PASU 3: KRIA GRÁFIKU ===
    imajen = my_graph.my_graphic_hotu(rezultadu)
    print(f"[3] Gráfiku: {len(imajen)} imajen salva iha output/grafiku/")

    # === PASU 4: KRIA RELATÓRIU ===
    arquivo_html = relatoriu.kria_html(file_xlsx, rezultadu)
    arquivo_excel = relatoriu.kria_excel(rezultadu)
    
    print(f"[4] Relatóriu HTML: {arquivo_html}")
    print(f"    Rezultadu Excel: {arquivo_excel}")
    print("\n🎉 PROSESU REMATA SUKSESU! Obrigadu!")


if __name__ == "__main__":
    play()