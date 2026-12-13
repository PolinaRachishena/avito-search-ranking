"""Выполнить notebook из корня репозитория и сохранить результаты ячеек."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    root = Path(__file__).resolve().parent
    required = ['train.csv.gz', 'test.csv.gz', 'sample_submission.csv', 'pack_submission.py']
    missing = [name for name in required if not (root / name).is_file()]
    if missing:
        raise FileNotFoundError('Положите в корень репозитория: ' + ', '.join(missing))
    path = root / 'submission.ipynb'
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(notebook, timeout=3600, kernel_name='avito-ranking',
                            resources={'metadata': {'path': str(root)}})
    print('Запуск:', path, flush=True)
    try:
        client.execute()
    finally:
        # При ошибке сохраняется её traceback; команда завершается с ошибкой.
        nbformat.write(notebook, path)
    print('Готово:', root / 'submission.csv', root / 'submission-top10.txt', sep='\n')


if __name__ == '__main__':
    main()
