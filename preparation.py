# Keep important columns
df = df ['title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x']

# Drop rows without titles or publish dates
df = df.dropna(subset=['title', 'publish_time'])

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# New feature: abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))