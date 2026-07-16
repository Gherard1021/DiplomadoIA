import os
import json
from typing import Dict, List
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import DeepLake

# Evita que Transformers intente usar TensorFlow si no lo necesitas
os.environ["USE_TF"] = "0"
os.environ["TRANSFORMERS_NO_TF"] = "1"


def load_config(path: str) -> Dict:
    """Carga el archivo JSON de configuración."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"No se encontró el archivo de configuración: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def resolve_document_paths(cfg: Dict) -> List[str]:
    """Resuelve uno o varios documentos (.pdf/.md) desde config.json.

    Prioridad:
    - document_paths: lista de rutas
    - pdf_paths: lista de rutas
    - document_path: ruta única
    - pdf_path: ruta única (compatibilidad hacia atrás)
    """
    if "document_paths" in cfg:
        raw_paths = cfg["document_paths"]
        if not isinstance(raw_paths, list) or not raw_paths:
            raise ValueError("'document_paths' debe ser una lista no vacía de rutas")
        doc_paths = [os.path.expanduser(str(path)) for path in raw_paths]
    elif "pdf_paths" in cfg:
        raw_paths = cfg["pdf_paths"]
        if not isinstance(raw_paths, list) or not raw_paths:
            raise ValueError("'pdf_paths' debe ser una lista no vacía de rutas")
        doc_paths = [os.path.expanduser(str(path)) for path in raw_paths]
    elif "document_path" in cfg:
        doc_paths = [os.path.expanduser(cfg["document_path"])]
    elif "pdf_path" in cfg:
        doc_paths = [os.path.expanduser(cfg["pdf_path"])]
    else:
        raise KeyError(
            "Falta una ruta de entrada. Usa 'document_paths', 'document_path', 'pdf_paths' o 'pdf_path' en config.json"
        )

    missing_files = [path for path in doc_paths if not os.path.exists(path)]
    if missing_files:
        missing_list = "\n".join(missing_files)
        raise FileNotFoundError(f"No se encontraron estos archivos:\n{missing_list}")

    supported_ext = {".pdf", ".md"}
    invalid_files = [path for path in doc_paths if os.path.splitext(path)[1].lower() not in supported_ext]
    if invalid_files:
        invalid_list = "\n".join(invalid_files)
        raise ValueError(f"Solo se permiten archivos .pdf o .md. Archivos inválidos:\n{invalid_list}")

    return doc_paths


def build_deeplake_db(cfg: Dict) -> None:
    """Crea (o sobreescribe) la base tensorial Deep Lake a partir de documentos .pdf/.md."""
    doc_paths = resolve_document_paths(cfg)

    dl_cfg = cfg["deeplake"]
    dataset_path = os.path.expanduser(dl_cfg["dataset_path"])
    overwrite = bool(dl_cfg.get("overwrite", False))

    emb_cfg = cfg["embedding"]
    model_name = emb_cfg["model_name"]
    device = emb_cfg.get("device", "cpu")
    normalize_embeddings = bool(emb_cfg.get("normalize_embeddings", True))

    split_cfg = cfg["splitter"]
    chunk_size = int(split_cfg["chunk_size"])
    chunk_overlap = int(split_cfg["chunk_overlap"])
    separators = split_cfg.get("separators", ["\n\n", "\n", ".", " ", ""])

    docs = []
    for doc_path in doc_paths:
        file_ext = os.path.splitext(doc_path)[1].lower()
        if file_ext == ".pdf":
            print(f"Cargando PDF: {doc_path}")
            loader = PyPDFLoader(doc_path)
        else:
            print(f"Cargando Markdown: {doc_path}")
            loader = TextLoader(doc_path, encoding="utf-8")

        loaded_docs = loader.load()
        docs.extend(loaded_docs)
        print(f"Fragmentos cargados de {os.path.basename(doc_path)}: {len(loaded_docs)}")

    print(f"Total de fragmentos cargados (todos los documentos): {len(docs)}")

    print(f"Dividiendo en fragmentos (chunk_size={chunk_size}, chunk_overlap={chunk_overlap})")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=separators
    )
    split_docs = splitter.split_documents(docs)
    print(f"Total de fragmentos generados: {len(split_docs)}")

    print(f"Cargando modelo de embeddings: {model_name} (device={device})")
    embeddings = HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={"device": device},
        encode_kwargs={"normalize_embeddings": normalize_embeddings}
    )

    print(f"Creando base Deep Lake en: {dataset_path} (overwrite={overwrite})")
    DeepLake.from_documents(
        documents=split_docs,
        embedding=embeddings,
        dataset_path=dataset_path,
        overwrite=overwrite
    )

    print("Base Deep Lake creada correctamente.")


if __name__ == "__main__":
    config_file = "config.json"
    cfg = load_config(config_file)
    build_deeplake_db(cfg)
