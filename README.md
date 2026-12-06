Fase 5 – Evaluación Final POA | Fundamentos de Programación (213022)

Universidad Nacional Abierta y a Distancia – UNAD
Programa: Ingeniería de Sistemas
Estudiante: Santiago José Pacheco Romero
Grupo: 213022_6
Tutor: Eder Leandro Cosme

Problema 2: Gestión de Menú de Restaurante y Aplicación de Promoción

Este proyecto implementa en Python una solución modular y estructurada para gestionar el menú de un restaurante almacenado en una matriz bidimensional con el formato:

text
[Nombre del producto, Categoría, Precio base]
Reglas de negocio implementadas
Matriz inicial con 8 productos distribuidos en 3 categorías (Platos Fuertes, Bebidas, Postres).
Aplicación automática de un 15 % de descuento únicamente a los productos que cumplan simultáneamente:
Pertenecer a la categoría objetivo (Platos Fuertes), y
Tener un precio base estrictamente mayor al umbral definido ($30.000 COP).
Los demás productos conservan su precio base original.
Impresión tabulada con nombre, categoría, precio base, precio final, indicador de promoción y ahorro total acumulado, junto con pruebas unitarias automatizadas (assert) para casos normales y casos borde.
Estructura del Repositorio
text
.
├── problema_2_restaurante.py   # Solución principal documentada y pruebas unitarias
└── README.md                   # Documentación del proyecto
Ejecución

Requiere Python 3.8 o superior (sin dependencias externas):

bash
python problema_2_restaurante.py
