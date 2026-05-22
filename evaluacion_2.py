from pymongo import MongoClient
from pprint import pprint
from db_config import get_mongo_uri

try:


# 1.   CONEXIÓN A MONGODB ATLAS

    uri = get_mongo_uri()
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    # Verifica conexión real
    client.admin.command("ping")
    print("\n CONEXIÓN EXITOSA A MONGODB ATLAS\n")


# 2.   BASE DE DATOS Y COLECCIÓN

    db = client["tienda_online"]
    collection = db["clientes"]
    print("Base de datos y colección listas.\n")


# 3.   LIMPIAR COLECCIÓN

    collection.delete_many({})
    print("Colección limpiada.\n")


# 4.    INSERTAR DOCUMENTOS

    clientes = [
        {
            "nombre": "María",
            "edad": 22,
            "correo": "maria@gmail.com",
            "direccion": {
                "ciudad": "Santiago",
                "comuna": "Maipú"
            },
            "compras": [
                {
                    "producto": "Mouse",
                    "precio": 15000
                },
                {
                    "producto": "Teclado",
                    "precio": 25000
                }
            ]
        },
        {
            "nombre": "Carlos",
            "edad": 30,
            "correo": "carlos@gmail.com",

            "direccion": {
                "ciudad": "Santiago",
                "comuna": "Providencia"
            },
            "compras": [
                {
                    "producto": "Monitor",
                    "precio": 120000
                }
            ]
        }
    ]
    resultado = collection.insert_many(clientes)
    print("Documentos insertados correctamente.\n")


# 5.   MOSTRAR TODOS LOS DOCUMENTOS

    print("\nTODOS LOS CLIENTES\n")
    for cliente in collection.find():
        pprint(cliente)
        print()


# 6.   BUSCAR UN DOCUMENTO

    print("\nBUSCAR CLIENTE MARÍA\n")
    cliente = collection.find_one({"nombre": "María"})
    pprint(cliente)
    print()

# 7.   ACTUALIZAR DOCUMENTO

    collection.update_one(
        {"nombre": "María"},
        {
            "$set": {
                "edad": 23
            }
        }
    )
    print("Edad de María actualizada.\n")


# 8.   ACTUALIZAR SUBDOCUMENTO

    collection.update_one(
        {"nombre": "Carlos"},
        {
            "$set": {
                "direccion.comuna": "Las Condes"
            }
        }
    )
    print("Comuna de Carlos actualizada.\n")

 
# 9.   AGREGAR ELEMENTO A ARREGLO

    collection.update_one(
        {"nombre": "María"},
        {
            "$push": {
                "compras": {
                    "producto": "Audífonos",
                    "precio": 30000
                }
            }
        }
    )
    print("Nueva compra agregada a María.\n")


# 10.   MOSTRAR DOCUMENTOS ACTUALIZADOS

    print("\nDOCUMENTOS ACTUALIZADOS\n")
    for cliente in collection.find():
        pprint(cliente)
        print()


# 11.   ELIMINAR SUBDOCUMENTO

    collection.update_one(
        {"nombre": "Carlos"},
        {
            "$unset": {
                "direccion": ""
            }
        }
    )
    print("Subdocumento dirección eliminado.\n")


# 12.   ELIMINAR DOCUMENTO

    collection.delete_one(
        {"nombre": "Carlos"}
    )
    print("Documento de Carlos eliminado.\n")


# 13. VISUALIZACIÓN FINAL

    print("\nCOLECCIÓN FINAL\n")
    for cliente in collection.find():
        pprint(cliente)
        print()
    print("Proceso CRUD completado correctamente.\n")

except Exception as e:
    print(" ERROR DE CONEXIÓN ")
    print(e)