import os
from pathlib import Path
from typing import List, Tuple

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

from app.core.config import settings

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


class RAGService:
    def __init__(self) -> None:
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150,
            separators=["\n\n", "\n", " ", ""],
        )
        self.documents: List[Document] = []

    def add_document(self, file_path: str) -> Tuple[bool, str]:
        if not os.path.exists(file_path):
            return False, "File not found"

        loader = PyPDFLoader(file_path)
        loaded_docs = loader.load()
        if not loaded_docs:
            return False, "No content found in document"

        chunks = self.text_splitter.split_documents(loaded_docs)
        self.documents.extend(chunks)
        return True, f"Indexed {len(chunks)} chunks"

    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, str]]:
        if not self.documents:
            return []

        query_lower = query.lower()
        matches = []
        for doc in self.documents:
            text = doc.page_content.lower()
            score = text.count(query_lower)
            if score > 0:
                matches.append((doc.page_content, doc.metadata.get("source", "unknown")))

        matches.sort(key=lambda item: item[0].lower().count(query_lower), reverse=True)
        return matches[:top_k]

    def answer(self, question: str) -> Tuple[str, List[str]]:
        results = self.search(question)
        if not results:
            return "No relevant document content found yet. Please upload a PDF first.", []

        context_parts = []
        sources = []
        for content, source in results:
            context_parts.append(content)
            sources.append(source)

        context = "\n\n".join(context_parts)
        response = (
            "Based on the uploaded document, here is a summary:\n\n"
            f"{context[:2000]}"
        )
        return response, sources
