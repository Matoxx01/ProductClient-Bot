import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from rag.ingest import get_chroma_collection, ingest_file
from config import settings

class DocsWatcher(FileSystemEventHandler):
    def __init__(self):
        super().__init__()
        self.collection = get_chroma_collection()

    def reingest_file(self, filepath: str):
        # We delete existing chunks belonging to this file first
        try:
            # Query the DB for any ids containing this source
            results = self.collection.get(
                where={"source": filepath}
            )
            if results and results.get("ids"):
                self.collection.delete(ids=results["ids"])
                print(f"-> Borrados chunks antiguos para {filepath}. Reingestando.")
                
            ingest_file(filepath, self.collection)
        except Exception as e:
            print(f"-> Error reingestando {filepath}: {e}")

    def on_modified(self, event):
        if event.src_path.endswith(".md"):
            print(f"MODIFICADO detectado: {event.src_path}")
            self.reingest_file(event.src_path)

    def on_created(self, event):
        if event.src_path.endswith(".md"):
            print(f"CREADO detectado: {event.src_path}")
            self.reingest_file(event.src_path)

def start_watcher():
    path = settings.rag_docs_path
    if not os.path.exists(path):
        print(f"Ruta docs_path no existe ({path}).")
        return

    event_handler = DocsWatcher()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    
    print(f"Watcher iniciado sobre: {path}. Monitoreando cambios (.md)...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    start_watcher()
