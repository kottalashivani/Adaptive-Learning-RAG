def __init__(self):
    os.makedirs("data", exist_ok=True)

    self.embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    self.create_table()