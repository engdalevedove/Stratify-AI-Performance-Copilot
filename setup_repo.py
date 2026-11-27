import os
import shutil

os.makedirs("docs", exist_ok=True)

# Renomeia o arquivo legado se ele estiver na mesma pasta
if os.path.exists("Prototipo Indicadores.html"):
    shutil.move("Prototipo Indicadores.html", "stratify_v1_legado.html")
    print("✅ Prototipo Indicadores.html renomeado para stratify_v1_legado.html")

print("✅ Pasta docs/ criada!")
print("👉 Agora salve os dois prints dentro de docs/ como:")
print("   - docs/fluxo_validado.png")
print("   - docs/trava_smart.png")