import pandas as pd

boq = pd.read_csv("../../data/boq_to_material.csv")
emission_factors = pd.read_csv("../../data/emission_factor.csv")



boq.columns = boq.columns.str.strip()
emission_factors.columns = emission_factors.columns.str.strip()

df = boq.merge(
    emission_factors,
    left_on="Mapped_Material",
    right_on="Material",
    how="left"
)

df.drop(columns=["Discipline_y"], inplace=True)
df.rename(columns={"Discipline_x": "Discipline"}, inplace=True)


df["Total_Emission"] = df["quantity"] * df["Emission_Factor"]

df.to_csv("boq_with_emissions.csv", index=False)

print("✅ Emission calculation completed successfully")