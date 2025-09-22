from wordcloud import WordCloud

text = " ".join(df['title'].dropna())
wc = WordCloud(width=800, height=400, background_color="white").generate(text)

plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.show()