from codelens.server import count_lines, find_todos


def make_project(tmp_path):
    (tmp_path / "a.py").write_text("x = 1\n# TODO: fix me\n")
    (tmp_path / "b.js").write_text("// TODO: later\nlet y = 2;\nlet z = 3;\n")
    return str(tmp_path)


def test_count_lines(tmp_path):
    assert count_lines(make_project(tmp_path)) == {".py": 2, ".js": 3}


def test_find_todos(tmp_path):
    todos = find_todos(make_project(tmp_path))
    assert len(todos) == 2
    assert any("fix me" in t for t in todos)


def test_ignores_node_modules(tmp_path):
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "x.js").write_text("// TODO: not mine\n")
    assert find_todos(str(tmp_path)) == []
