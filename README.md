## Ventajas de usar _stubs_ y pruebas con pytest

- **Independencia de componentes externos**  
  Los _stubs_ simulan la base de datos y la autenticación sin depender de sistemas reales, haciendo que las pruebas sean rápidas y confiables.

- **Facilidad para aplicar el desarrollo Top-Down**  
  Se pueden definir y ejecutar pruebas incluso antes de que todos los módulos reales estén implementados, lo que acelera el desarrollo.

- **Pruebas reproducibles y controladas**  
  Cada ejecución inicia en condiciones idénticas (usuarios, libros, estados), garantizando resultados consistentes.

- **Detección temprana de errores**  
  Los fallos se detectan al instante cuando una prueba no pasa, reduciendo el riesgo de errores en producción.

- **Documentación viva del sistema**  
  Las pruebas describen de manera práctica cómo debe comportarse el software en distintos escenarios.

- **Escalabilidad en el desarrollo**  
  Es sencillo agregar nuevos casos de prueba sin alterar la lógica central, lo que asegura la calidad del proyecto a largo plazo.

  ![alt text](image-1.png)
