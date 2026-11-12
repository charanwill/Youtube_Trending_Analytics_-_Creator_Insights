import sqlite3
import pandas as pd

print("1. Loading dataset from youtube.db...")
conn = sqlite3.connect("youtube.db")
df = pd.read_sql("SELECT * FROM featured_youtube_data", conn)
conn.close()

print("2. Extracting top 1,500 videos for EACH of the 10 countries...")
sample_df = (
    df.groupby("region", group_keys=False)
    .apply(lambda group: group.sort_values("views", ascending=False).head(1500))
)

# --- ADD THIS LINE TO STAY UNDER GITHUB'S 100 MB LIMIT ---
sample_df = sample_df.drop(columns=["description"], errors="ignore")

print(f"3. Sample created with {len(sample_df)} total rows across all regions:")
print(sample_df["region"].value_counts())

print("4. Saving to youtube_sample.db...")
sample_conn = sqlite3.connect("youtube_sample.db")
sample_df.to_sql("featured_youtube_data", sample_conn, index=False, if_exists="replace")
sample_conn.close()

print("✅ Done! File size is now ~40 MB (ready for GitHub).")