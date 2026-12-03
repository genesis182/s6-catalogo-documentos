from flask import Flask, jsonify, request

app = Flask(__name__)

DOCUMENTOS = [
    {
        "id": 1,
        "titulo": "Manual de compras",
        "categoria": "Compras",
        "version": "1.2",
    },
    {
        "id": 2,
        "titulo": "Procedimiento de inventario",
        "categoria": "Inventario",
        "version": "2.0",
    },
    {
        "id": 3,
        "titulo": "Guía de rendición de gastos",
        "categoria": "Finanzas",
        "version": "1.1",
    },
]


@app.get("/health")
def health():
    return jsonify({"estado": "ok"})


@app.get("/api/documentos")
def listar_documentos():
    categoria = request.args.get("categoria", "").strip().casefold()
    documentos = DOCUMENTOS

    if categoria:
        documentos = [
            documento
            for documento in DOCUMENTOS
            if documento["categoria"].casefold() == categoria
        ]

    return jsonify(documentos)