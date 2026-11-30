import mysql.connector

# conexion a la base de datos
database = mysql.connector.connect(
    host="Localhost",
    user="root",
    passwd="",
    database= "master_python"
)

# ¿La conexion ha sido correcta?
#print(database)
#cursor que nos permite ejecutar las consultas
cursor = database.cursor(buffered=True)
#crear base de datos
"""
cursor.execute("CREATE DATABASE IF NOT EXISTS master_python")
# Mostrar bases de datos creadas
cursor.execute("SHOW DATABASES")

for bd in cursor:
    print(bd)
"""

#Crear tablas
cursor.execute("""
    CREATE TABLE IF NOT EXISTS vehiculos(
    id int(10) auto_increment not null,
    marca varchar(40) not null,
    modelo varchar(40) not null,
    precio float(10, 2) not  null,
    CONSTRAINT pk_vehiculo PRIMARY KEY(id)
    )
    """)
"""
# Mostrar las tablas creadas en la base de datos
cursor.execute("SHOW TABLES")
"""
for table in cursor:
    print(table)

# Insertar registros en la tabla
#cursor.execute("INSERT INTO vehiculos VALUES(null, 'Opel', 'Astra', 18500)")
database.commit()

# Inserción masiva
carros = (
    ('Seat', 'Ibiza', 5000),
    ('Renault', 'Clio', 15000),
    ('Citroen', 'Saxo', 2000),
    ('Mercedes', 'Clase C', 35000)
)

#cursor.executemany("INSERT INTO vehiculos VALUES(null, %s, %s, %s)", carros)
database.commit()

# Listar información de la base de datos
cursor.execute("SELECT * FROM vehiculos WHERE precio <= 5000 AND marca = 'Seat'")
result = cursor.fetchall()

print("---- TODOS MIS CARROS ----")
for carro in result:
    print(carro[1], carro[3])

cursor.execute("SELECT * FROM vehiculos")
carro = cursor.fetchone()
print(carro)

# Eliminar datos
#cursor.execute("DELETE FROM vehiculos WHERE marca = 'Renault'")
#database.commit()

cursor.execute("DELETE FROM vehiculos WHERE marca = 'Mercedes'")
database.commit()

print(cursor.rowcount, "borrados!!")

# Actualizar
#cursor.execute("UPDATE vehiculos SET modelo = 'Leon' WHERE marca = 'Seat'")
#database.commit()

cursor.execute("UPDATE vehiculos SET modelo = 'León' WHERE marca = 'Seat'")
database.commit()

print(cursor.rowcount, "actualizados!!")