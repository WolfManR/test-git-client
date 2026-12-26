# md-toc

Мини-утилита: генерирует оглавление (table of contents) из заголовков
Markdown-файла и вставляет его между маркерами `<!-- toc -->` и `<!-- /toc -->`.

Зависимости: только стандартная библиотека Python 3.

## Usage

    python md_toc.py README.md          # вставить/обновить оглавление
    python md_toc.py README.md --check  # проверить, что оглавление актуально

## Tests

    python -m unittest test_toc.py -v
- update v1.1: performance notes
- note: v1.1.1 hotfix
