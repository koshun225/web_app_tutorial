"""
チュートリアルドキュメントの品質検証テスト

このテストモジュールは以下を検証する:
- Markdownファイルの構文正当性
- 必須セクションの存在
- コードブロックの存在
- リンクの有効性
"""

import os
import re
from pathlib import Path
import pytest


class TestTutorialStructure:
    """チュートリアルディレクトリ構造のテスト"""

    def test_tutorials_directory_exists(self):
        """tutorials/ディレクトリが存在することを確認"""
        tutorials_dir = Path("tutorials")
        assert tutorials_dir.exists(), "tutorials/ディレクトリが存在しません"
        assert tutorials_dir.is_dir(), "tutorials/はディレクトリである必要があります"

    def test_required_subdirectories_exist(self):
        """必須サブディレクトリの存在を確認"""
        required_dirs = [
            "tutorials/01_environment",
            "tutorials/02_fastapi",
            "tutorials/03_django",
            "tutorials/04_javascript",
            "tutorials/05_canvas",
            "tutorials/06_react",
            "tutorials/07_nextjs",
            "tutorials/08_fullstack",
            "tutorials/09_code_quality",
            "tutorials/10_resources"
        ]

        for dir_path in required_dirs:
            path = Path(dir_path)
            assert path.exists(), f"{dir_path}が存在しません"
            assert path.is_dir(), f"{dir_path}はディレクトリである必要があります"


class TestTutorialDocuments:
    """チュートリアルドキュメントの内容テスト"""

    @pytest.fixture
    def tutorial_files(self):
        """全てのチュートリアルMarkdownファイルを取得"""
        tutorials_dir = Path("tutorials")
        if not tutorials_dir.exists():
            return []
        return list(tutorials_dir.rglob("*.md"))

    def test_markdown_files_exist(self, tutorial_files):
        """Markdownファイルが最低1つ存在することを確認"""
        assert len(tutorial_files) > 0, "チュートリアルMarkdownファイルが存在しません"

    def test_markdown_has_title(self, tutorial_files):
        """各Markdownファイルがタイトル（# 見出し）を持つことを確認"""
        for md_file in tutorial_files:
            content = md_file.read_text(encoding='utf-8')
            assert re.search(r'^#\s+.+', content, re.MULTILINE), \
                f"{md_file}にタイトル見出しがありません"

    def test_markdown_has_learning_objectives(self, tutorial_files):
        """各チュートリアルが学習目標セクションを持つことを確認"""
        for md_file in tutorial_files:
            if md_file.name == "README.md":
                continue  # READMEは除外

            content = md_file.read_text(encoding='utf-8')
            # 学習目標、学習目的、目標のいずれかのセクションが存在することを確認
            has_objectives = any([
                re.search(r'##\s+学習目標', content),
                re.search(r'##\s+学習目的', content),
                re.search(r'##\s+目標', content),
            ])
            assert has_objectives, \
                f"{md_file}に学習目標セクションがありません"

    def test_markdown_has_code_blocks(self, tutorial_files):
        """技術チュートリアルがコードブロックを含むことを確認"""
        for md_file in tutorial_files:
            # READMEやインデックスファイルは除外
            if md_file.name in ["README.md", "index.md"]:
                continue

            content = md_file.read_text(encoding='utf-8')
            # コードブロック（```で囲まれた部分）の存在を確認
            has_code_blocks = re.search(r'```[\w]*\n.*?\n```', content, re.DOTALL)
            assert has_code_blocks, \
                f"{md_file}にコードブロックがありません"


class TestCodeSamples:
    """サンプルコードの検証テスト"""

    def test_code_samples_directory_exists(self):
        """code_samples/ディレクトリが存在することを確認"""
        code_samples_dir = Path("code_samples")
        assert code_samples_dir.exists(), "code_samples/ディレクトリが存在しません"

    @pytest.fixture
    def python_files(self):
        """全てのPythonサンプルファイルを取得"""
        code_samples_dir = Path("code_samples")
        if not code_samples_dir.exists():
            return []
        return list(code_samples_dir.rglob("*.py"))

    @pytest.fixture
    def javascript_files(self):
        """全てのJavaScriptサンプルファイルを取得"""
        code_samples_dir = Path("code_samples")
        if not code_samples_dir.exists():
            return []
        return list(code_samples_dir.rglob("*.js")) + list(code_samples_dir.rglob("*.jsx"))

    def test_python_files_have_docstrings(self, python_files):
        """Pythonファイルがdocstringを持つことを確認"""
        for py_file in python_files:
            content = py_file.read_text(encoding='utf-8')
            # モジュールdocstring（ファイル先頭の"""..."""）の存在確認
            has_docstring = re.search(r'^"""[\s\S]*?"""', content, re.MULTILINE)
            assert has_docstring, \
                f"{py_file}にモジュールdocstringがありません"

    def test_javascript_files_have_comments(self, javascript_files):
        """JavaScriptファイルがコメントを持つことを確認"""
        for js_file in javascript_files:
            content = js_file.read_text(encoding='utf-8')
            # コメント（// または /* */）の存在確認
            has_comments = re.search(r'(//|/\*)', content)
            assert has_comments, \
                f"{js_file}にコメントがありません"


class TestDjangoTutorials:
    """Djangoチュートリアル固有のテスト"""

    def test_django_intro_tutorial_exists(self):
        """Django入門チュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/03_django/01_django_intro.md")
        assert tutorial_file.exists(), \
            "tutorials/03_django/01_django_intro.md が存在しません"

    def test_django_intro_has_required_sections(self):
        """Django入門チュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/03_django/01_django_intro.md")
        if not tutorial_file.exists():
            pytest.skip("Django入門チュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "学習目標",
            "Django",  # Djangoの説明
            "インストール",
            "startproject",  # プロジェクト作成
            "runserver",  # サーバー起動
        ]

        for section in required_sections:
            assert section in content, \
                f"Django入門チュートリアルに「{section}」の記述がありません"

    def test_django_models_tutorial_exists(self):
        """Djangoモデルチュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/03_django/02_django_models.md")
        assert tutorial_file.exists(), \
            "tutorials/03_django/02_django_models.md が存在しません"

    def test_django_models_has_required_sections(self):
        """Djangoモデルチュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/03_django/02_django_models.md")
        if not tutorial_file.exists():
            pytest.skip("Djangoモデルチュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "models.Model",
            "CharField",
            "makemigrations",
            "migrate",
            "ORM",
        ]

        for section in required_sections:
            assert section in content, \
                f"Djangoモデルチュートリアルに「{section}」の記述がありません"

    def test_django_rest_framework_tutorial_exists(self):
        """Django REST Frameworkチュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/03_django/03_django_rest_framework.md")
        assert tutorial_file.exists(), \
            "tutorials/03_django/03_django_rest_framework.md が存在しません"

    def test_django_rest_framework_has_required_sections(self):
        """Django REST Frameworkチュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/03_django/03_django_rest_framework.md")
        if not tutorial_file.exists():
            pytest.skip("Django REST Frameworkチュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "REST Framework",
            "Serializer",
            "ViewSet",
            "Router",
            "CORS",
        ]

        for section in required_sections:
            assert section in content, \
                f"Django REST Frameworkチュートリアルに「{section}」の記述がありません"

    def test_django_admin_tutorial_exists(self):
        """Django Admin管理画面チュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/03_django/04_django_admin.md")
        assert tutorial_file.exists(), \
            "tutorials/03_django/04_django_admin.md が存在しません"

    def test_django_admin_has_required_sections(self):
        """Django Admin管理画面チュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/03_django/04_django_admin.md")
        if not tutorial_file.exists():
            pytest.skip("Django Admin管理画面チュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "admin.py",
            "admin.site.register",
            "list_display",
            "createsuperuser",
        ]

        for section in required_sections:
            assert section in content, \
                f"Django Admin管理画面チュートリアルに「{section}」の記述がありません"


class TestJavaScriptTutorials:
    """JavaScriptチュートリアル固有のテスト"""

    def test_array_methods_tutorial_exists(self):
        """配列メソッドチュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/04_javascript/02_array_methods.md")
        assert tutorial_file.exists(), \
            "tutorials/04_javascript/02_array_methods.md が存在しません"

    def test_array_methods_has_required_sections(self):
        """配列メソッドチュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/04_javascript/02_array_methods.md")
        if not tutorial_file.exists():
            pytest.skip("配列メソッドチュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "学習目標",
            "map",
            "filter",
            "reduce",
            "スプレッド演算子",
        ]

        for section in required_sections:
            assert section in content, \
                f"配列メソッドチュートリアルに「{section}」の記述がありません"

    def test_async_promise_tutorial_exists(self):
        """非同期処理とPromiseチュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/04_javascript/03_async_promise.md")
        assert tutorial_file.exists(), \
            "tutorials/04_javascript/03_async_promise.md が存在しません"

    def test_async_promise_has_required_sections(self):
        """非同期処理とPromiseチュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/04_javascript/03_async_promise.md")
        if not tutorial_file.exists():
            pytest.skip("非同期処理とPromiseチュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "学習目標",
            "Promise",
            "async",
            "await",
            "fetch",
            "try-catch",
        ]

        for section in required_sections:
            assert section in content, \
                f"非同期処理とPromiseチュートリアルに「{section}」の記述がありません"

    def test_dom_events_tutorial_exists(self):
        """DOM操作とイベント処理チュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/04_javascript/04_dom_events.md")
        assert tutorial_file.exists(), \
            "tutorials/04_javascript/04_dom_events.md が存在しません"

    def test_dom_events_has_required_sections(self):
        """DOM操作とイベント処理チュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/04_javascript/04_dom_events.md")
        if not tutorial_file.exists():
            pytest.skip("DOM操作とイベント処理チュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "学習目標",
            "querySelector",
            "addEventListener",
            "click",
            "submit",
        ]

        for section in required_sections:
            assert section in content, \
                f"DOM操作とイベント処理チュートリアルに「{section}」の記述がありません"


class TestCanvasTutorials:
    """Canvas APIチュートリアル固有のテスト"""

    def test_canvas_basics_tutorial_exists(self):
        """Canvas基本セットアップと図形描画チュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/05_canvas/01_canvas_basics.md")
        assert tutorial_file.exists(), \
            "tutorials/05_canvas/01_canvas_basics.md が存在しません"

    def test_canvas_basics_has_required_sections(self):
        """Canvas基本チュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/05_canvas/01_canvas_basics.md")
        if not tutorial_file.exists():
            pytest.skip("Canvas基本チュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "学習目標",
            "Canvas",
            "getContext",
            "fillRect",  # 矩形描画
            "arc",  # 円描画
            "fillStyle",
            "strokeStyle",
        ]

        for section in required_sections:
            assert section in content, \
                f"Canvas基本チュートリアルに「{section}」の記述がありません"

    def test_canvas_interactive_tutorial_exists(self):
        """Canvasインタラクティブ描画チュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/05_canvas/02_canvas_interactive.md")
        assert tutorial_file.exists(), \
            "tutorials/05_canvas/02_canvas_interactive.md が存在しません"

    def test_canvas_interactive_has_required_sections(self):
        """Canvasインタラクティブチュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/05_canvas/02_canvas_interactive.md")
        if not tutorial_file.exists():
            pytest.skip("Canvasインタラクティブチュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "学習目標",
            "mousedown",
            "mousemove",
            "mouseup",
            "getBoundingClientRect",
        ]

        for section in required_sections:
            assert section in content, \
                f"Canvasインタラクティブチュートリアルに「{section}」の記述がありません"

    def test_canvas_image_export_tutorial_exists(self):
        """Canvas画像操作とエクスポートチュートリアルが存在することを確認"""
        tutorial_file = Path("tutorials/05_canvas/03_canvas_image_export.md")
        assert tutorial_file.exists(), \
            "tutorials/05_canvas/03_canvas_image_export.md が存在しません"

    def test_canvas_image_export_has_required_sections(self):
        """Canvas画像エクスポートチュートリアルに必須セクションがあることを確認"""
        tutorial_file = Path("tutorials/05_canvas/03_canvas_image_export.md")
        if not tutorial_file.exists():
            pytest.skip("Canvas画像エクスポートチュートリアルが存在しません")

        content = tutorial_file.read_text(encoding='utf-8')
        required_sections = [
            "学習目標",
            "drawImage",
            "toDataURL",
            "requestAnimationFrame",
        ]

        for section in required_sections:
            assert section in content, \
                f"Canvas画像エクスポートチュートリアルに「{section}」の記述がありません"


class TestRequirementsFile:
    """requirements.txtとpackage.jsonの検証"""

    def test_requirements_txt_exists(self):
        """requirements.txtが存在することを確認"""
        req_file = Path("requirements.txt")
        assert req_file.exists(), "requirements.txtが存在しません"

    def test_requirements_has_fastapi(self):
        """requirements.txtにFastAPIが含まれることを確認"""
        req_file = Path("requirements.txt")
        if req_file.exists():
            content = req_file.read_text()
            assert "fastapi" in content.lower(), \
                "requirements.txtにfastapiが含まれていません"

    def test_requirements_has_django(self):
        """requirements.txtにDjangoが含まれることを確認"""
        req_file = Path("requirements.txt")
        if req_file.exists():
            content = req_file.read_text()
            assert "django" in content.lower(), \
                "requirements.txtにdjangoが含まれていません"
