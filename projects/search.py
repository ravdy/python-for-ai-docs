from ops import documents


def search(question):
    import chromadb
    collection = chromadb.EphemeralClient().get_or_create_collection("runbooks")
    docs = documents()
    collection.upsert(ids=list(docs), documents=list(docs.values()))
    result = collection.query(query_texts=[question], n_results=1)
    return result["ids"][0][0], result["documents"][0][0]


if __name__ == "__main__":
    print(search("The filesystem is running out of space"))
