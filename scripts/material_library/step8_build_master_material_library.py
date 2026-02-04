import pandas as pd

df = pd.read_csv("../../outputs/boq_material_phrases.csv")

def classify_material(mat):
    if not isinstance(mat, str):
        return ("Other", "General")

    mat = mat.lower()

    if mat in ["grille", "diffuser", "duct", "louver"]:
        return ("Air Distribution", "HVAC")
    if mat in ["pump", "fan"]:
        return ("Mechanical Equipment", "HVAC")
    if mat in ["pipe", "valve", "basin", "wc", "cistern"]:
        return ("Plumbing Fixture", "Plumbing")
    if mat in ["switch", "socket", "cable", "light"]:
        return ("Electrical Device", "Electrical")

    return ("Other", "General")


library = []

for mat in df["material_phrase"].dropna().unique():
    category, discipline = classify_material(mat)

    library.append({
        "Material_Code": f"AUTO-{mat.upper()}",
        "Clean_Material_Name": mat.title(),
        "Category": category,
        "Discipline": discipline
    })

lib_df = pd.DataFrame(library)
lib_df.to_csv("../../outputs/ALL_BoQ_Material_Items.csv", index=False)

print("Master Material Library created.")
