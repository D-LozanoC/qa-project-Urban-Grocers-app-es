# Urban Grocers API: pruebas automatizadas de creación de kits

## Descripción del proyecto

Este proyecto automatiza las pruebas del parámetro `name` del endpoint de creación de kits de productos de la API de **Urban Grocers**. El objetivo es verificar que el servicio acepte los datos válidos y rechace los inválidos, de acuerdo con la lista de comprobación del Sprint 8 de QA.

Las pruebas cubren los límites de longitud del nombre (1 y 511 caracteres), nombres vacíos o demasiado largos, caracteres especiales, espacios, números como texto, ausencia del parámetro y un tipo de dato incorrecto.

## Documentación de la API

La documentación de la API se consulta en la ruta `/docs/` del servidor de Urban Grocers que se inicia desde la plataforma de TripleTen:

`https://<URL-DEL-SERVIDOR>/docs/`

En la documentación, consulta **Main.Kits → Crear un kit** para identificar el endpoint, los parámetros y los encabezados necesarios. La URL es temporal: cada vez que inicies el servidor para ejecutar o entregar el proyecto, actualiza la URL base en `configuration.py`.

## Tecnologías y técnicas

- **Python 3:** lenguaje utilizado para implementar las pruebas.
- **pytest:** ejecución y organización de los casos de prueba.
- **Requests:** envío de solicitudes HTTP a la API.
- **API REST y JSON:** comunicación con el servicio mediante cuerpos de solicitud y respuestas JSON.
- **Pruebas positivas y negativas:** verificación de datos aceptados y rechazados.
- **Valores límite y particiones de equivalencia:** comprobación de longitudes, valores vacíos y tipos de datos.

## Estructura del proyecto

- `configuration.py`: URL base y rutas de la API.
- `data.py`: datos utilizados en las solicitudes de prueba.
- `sender_stand_request.py`: funciones para enviar solicitudes a la API.
- `create_kit_name_kit_test.py`: pruebas automatizadas del campo `name`.
- `.gitignore`: archivos y carpetas que Git debe excluir.
- `README.md`: descripción del proyecto e instrucciones de ejecución.

## Requisitos previos

- Python 3 instalado.
- Git, para clonar el repositorio.
- Acceso al servidor de Urban Grocers desde TripleTen.
- Las bibliotecas `pytest` y `requests` instaladas.

## Configuración y ejecución de las pruebas

1. Inicia el servidor de Urban Grocers desde TripleTen y copia la URL que se muestra.
2. Abre `configuration.py` y actualiza la URL base con la dirección del servidor activo.
3. Abre una terminal en la carpeta raíz del proyecto.
4. Instala las dependencias necesarias:

   ```bash
   python -m pip install pytest requests
   ```

5. Ejecuta las pruebas:

   ```bash
   python -m pytest create_kit_name_kit_test.py -v
   ```

6. Revisa el resultado de cada caso en la terminal. Las respuestas HTTP `201` y `400` son resultados esperados en distintos escenarios: los datos válidos deben crear el kit y los datos inválidos deben ser rechazados, de acuerdo con cada caso de prueba.

## Consideraciones

- Usa una URL activa del servidor; la dirección puede cambiar al reiniciarlo.
- Las solicitudes de creación de kits deben incluir el encabezado `Authorization` con el `authToken` del usuario correspondiente, según lo establecido en la documentación de la API.
- Antes de subir los cambios, verifica que las pruebas estén actualizadas y que no se incluyan archivos temporales, cachés ni datos sensibles en el repositorio.
