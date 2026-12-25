from app.integrations.chroma_integration import (
    get_document_collection
)

collection = get_document_collection()

print("Collection name:", collection.name)
print("Total chunks:", collection.count())

data = collection.get(
    include=["documents", "metadatas"]
)

for index, document in enumerate(data["documents"]):

    print("\n------------------------------")
    print("Chunk:", index + 1)
    print("Content:", document[:300])

    print("Metadata:", data["metadatas"][index])