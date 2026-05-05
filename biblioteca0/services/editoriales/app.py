from usuarios.conexion import *
from editorial import mi_editorial


programa = Flask(__name__)
api = Api(programa)

class ListarEditorial(Resource):
    def get(self):
        editorial = mi_editorial.listar()
        return jsonify({"mensaje": "editorial","data": editorial})
    def post(self):
        nuevo=request.json
        resultado = mi_editorial.consultar(nuevo["id"])
        if len(resultado)==0:
            mi_editorial.agregar(nuevo["id"],nuevo["nombre"],nuevo["idPais"])
            return jsonify({"mensaje":"editorial agregado con éxito"})
        else:
            return jsonify({"mensaje":"Id de editorial ya existe"})

class Editorial(Resource):
    def get(self,id):
        resultado = mi_editorial.consultar(id)
        if len(resultado)==0:
            return jsonify({"mensaje":"editorial no encontrado"})
        else:
            return jsonify({"mensaje":"editorial encontrado","editorial":resultado[0]})
    def put(self,id):
        nuevo=request.json
        resultado = mi_editorial.consultar(id)
        if len(resultado)==0:
            return jsonify({"mensaje":"editorial no existe"})
        else:
            mi_editorial.modificar(nuevo["ideditorial"],nuevo["nombre"],nuevo["idPais"])
            return jsonify({"mensaje":"editorial modificado con éxito"})
    def delete(self,id):
        resultado = mi_editorial.consultar(id)
        if len(resultado)==0:
            return jsonify({"mensaje":"editorial no existe"})
        else:
            mi_editorial.eliminar(id)
            return jsonify({"mensaje":"editorial eliminado con éxito!"})
    

api.add_resource(ListarEditorial, "/editoriales")
api.add_resource(Editorial,"/editorial/<ideditorial>")

if __name__=="__main__":
    programa.run(host="0.0.0.0",debug=True,port=5080)