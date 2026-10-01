import pandas as pd
import glob
import os

SUMMARY_DIR = r"bbl_season_summary"

files = sorted(glob.glob(os.path.join(SUMMARY_DIR, "*_matches.csv")))

print(f"Total files: {len(files)}\n")

for file in files:
    season = os.path.basename(file).replace("_matches.csv", "")
    
    df = pd.read_csv(file, encoding="utf-8")
    
    # Emoji hatao - simple text
    def clean_pitch_type(val):
        if pd.isna(val):
            return "Unknown"
        val = str(val)
        if "Batting" in val:
            return "Batting Friendly"
        elif "Balanced" in val:
            return "Balanced"
        elif "Slow" in val:
            return "Slow / Bowling"
        else:
            return "Unknown"
    
    df["pitch_type"] = df["pitch_type"].apply(clean_pitch_type)
    
    # UTF-8 (no BOM) mein save karo
    df.to_csv(file, index=False, encoding="utf-8")
    
    print(f"{season}: ✅ cleaned")

print("\n" + "=" * 60)
print("✅ SAARI FILES MEIN EMOJI HAT GAYE!")
print("=" * 60)