"""Utility functions for handling vector embeddings and FAISS index.

This module originally only provided ``save_index`` and ``load_index`` helpers.
The application (``app/main.py``) expects two additional symbols to be
available:

* ``model`` – an instance of ``SentenceTransformer`` configured via
  ``app.config.MODEL_NAME``.
* ``build_index`` – a function that creates a FAISS index from the FAQ data
  and returns ``(index, data)`` where ``data`` is the original list of FAQ
  entries.

The missing symbols caused an ``ImportError`` when ``app/main.py`` attempted
to import them.  The implementation below adds the required imports, creates a
global ``model`` and provides a robust ``build_index`` function that:

1. Loads the FAQ data using ``app.utils.load_faq_data``.
2. Encodes the ``question`` field of each entry with the transformer model.
3. Constructs a ``faiss.IndexFlatL2`` index (the most common choice for
   dense vectors) with the appropriate dimensionality.
4. Adds the vectors to the index and returns both the index and the raw data.

The rest of the file (``save_index``/``load_index``) remains unchanged.
"""

import faiss
import numpy as np
import pickle
import os
from app.config import VECTOR_DB_PATH, MODEL_NAME
from app.utils import load_faq_data
from sentence_transformers import SentenceTransformer

# Global model instance used throughout the application.
model = SentenceTransformer(MODEL_NAME)

def save_index(index, data):
    os.makedirs(VECTOR_DB_PATH, exist_ok=True)

    faiss.write_index(index, f"{VECTOR_DB_PATH}/index.faiss")

    with open(f"{VECTOR_DB_PATH}/data.pkl", "wb") as f:
        pickle.dump(data, f)


def load_index():
    index = faiss.read_index(f"{VECTOR_DB_PATH}/index.faiss")

    with open(f"{VECTOR_DB_PATH}/data.pkl", "rb") as f:
        data = pickle.load(f)

    return index, data

def build_index():
    """Create a FAISS index from the FAQ dataset.

    Returns
    -------
    tuple
        ``(index, data)`` where ``index`` is a ``faiss.IndexFlatL2`` instance
        containing the vector embeddings of each FAQ question and ``data`` is
        the original list of FAQ dictionaries.
    """
    # Load raw FAQ entries.
    data = load_faq_data()

    # Extract the question texts for encoding.
    questions = [item["question"] for item in data]

    # Encode questions into dense vectors.
    vectors = model.encode(questions, convert_to_numpy=True)

    # Ensure vectors are a NumPy array of type float32 (required by FAISS).
    vectors = np.asarray(vectors, dtype=np.float32)

    # Create a flat (brute‑force) L2 index.
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors)

    return index, data