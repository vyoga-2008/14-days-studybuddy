from studybuddy.loaders import load_all
from chains import summarise_chain

docs = load_all("data")

# Select pages 3 to 6
selected_pages = docs[2:6]

# Combine their text
text = "\n\n".join(
    doc.page_content for doc in selected_pages
)

print("Input characters:", len(text))

summary = summarise_chain(text)

print("\n--- STUDYBUDDY SUMMARY ---")
print(summary)