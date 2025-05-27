from flask import Flask, jsonify, request
from prettytable import PrettyTable

from lexer import LexicalAnalyzer
from semantic_analyzer import SemanticAnalyzer
from syntax_analyzer import SyntaxAnalyzer

app = Flask(__name__)


@app.route("/analyze", methods=["POST"])
def analyze_code():
    data = request.get_json()
    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]
    response = {
        "lexical": None,
        "syntax": None,
        "semantic": None,
        "tokens_table": None,
    }

    # Лексический анализ
    try:
        lexer = LexicalAnalyzer(code)
        tokens = lexer.tokenize()
        response["lexical"] = "OK"

        # Формируем таблицу токенов
        table = PrettyTable()
        table.field_names = [
            "Token Type",
            "Token",
            "Token Number",
            "Line Number",
            "Token in Line",
        ]
        for token in tokens:
            table.add_row(token)
        response["tokens_table"] = str(table)

    except Exception as e:
        response["lexical"] = f"Lexical error: {str(e)}"
        return jsonify(response)

    # Синтаксический анализ
    try:
        parser = SyntaxAnalyzer(tokens)
        parser.parse_program()
        response["syntax"] = "OK"
    except SyntaxError as e:
        response["syntax"] = f"Syntax error: {str(e)}"
        return jsonify(response)
    except Exception as e:
        response["syntax"] = f"Syntax error: {str(e)}"
        return jsonify(response)
    
    # Семантический анализ
    try:
        analyzer = SemanticAnalyzer(tokens)
        result = analyzer.analyze()
        response["semantic"] = result
    except Exception as e:
        response["semantic"] = f"Semantic error: {str(e)}"

    return jsonify(response)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
