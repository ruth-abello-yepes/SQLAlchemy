from flask import Blueprint 
from flasgger import swag_from 
from app.services import ( 
    categoria_list,
    categoria_detail,
    categoria_add,
    categoria_update,
    categoria_delete
)
categoria_bp = Blueprint('categoria', __name__)

#LISTAR CATEGORIAS
@swag_from({
    "summary": "Consultar general de categorías",
    "responses": {
        200: {"description": "Lista de categorías"},
        404: {"description": "No se encontraron categorías"}
    }
})
@categoria_bp.route('/categorias', methods=['GET'])
def get_categoria_list():
    return categoria_list()

# DETALLE CATEGORIA
@swag_from({
    "summary": "Consulta individual de categoría",
    "parameters": [
        {
            "name": "categoria_id",
            "in": "path",
            "type": "integer",
            "required": True,
            "description": "ID de la categoría"
        }
    ],
    "responses": {
        200: {"description": "Detalle de la categoría"},
        404: {"description": "Categoría no encontrada"}
    }
})

@categoria_bp.route('/categorias/<int:categoria_id>', methods=['GET'])
def get_categoria_detail(categoria_id):
    return categoria_detail(categoria_id)

# CREAR CATEGORIA
@swag_from({
    "summary": "Registro de categoria",
    "parameters": [
        {
            "name": "body",
            "in": "body",
            "required": True,
            "schema": {
                "type": "object", 
                "required": ["nombre"],
                "properties": {
                    "nombre": {"type": "string", "example":"Electrónica"}
                }
            }
        }
    ],
    "responses": {
        201: {"description": "Categoría creada exitosamente"},
        400: {"description": "Error en el registro"}
    }
})
@categoria_bp.route('/categorias', methods=['POST'])
def create_categoria():
    return categoria_add()

# ACTUALIZAR CATEGORIA
@categoria_bp.route('/categorias/<int:categoria_id>', methods=['PUT'])
def get_categoria_update(categoria_id): 
    return categoria_update(categoria_id) 

# ELIMINAR CATEGORIA 
@categoria_bp.route("/categorias/<int:categoria_id>", methods=["DELETE"]) 
def get_categoria_delete(categoria_id): 
    return categoria_delete(categoria_id)

