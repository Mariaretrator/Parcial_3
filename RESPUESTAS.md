## Parte 1 - Estrategia CI/CD

### 1. Diferencia entre CI y CD 
Aunque son conceptos complementarios en DevOps, tienen alcances distintos:

* **CI (Continuous Integration - Integración Continua):**
    Se enfoca en la etapa de desarrollo. Es la práctica de integrar código en un repositorio compartido de manera frecuente (varias veces al día). Cada integración dispara automáticamente una compilación y pruebas unitarias para detectar errores de forma temprana, antes de que el código se acumule.

* **CD (Continuous Delivery/Deployment - Entrega/Despliegue Continuo):**
    Se enfoca en la etapa de lanzamiento.
    * *Continuous Delivery:* Garantiza que el código esté siempre en un estado desplegable. El despliegue a producción es manual pero de bajo riesgo.
    * *Continuous Deployment:* Automatiza todo el camino hasta producción. Si el código pasa las pruebas automáticas, se actualiza en el entorno real sin intervención humana.

### 2. Selección de Herramientas 
Para la implementación del pipeline se seleccionaron las siguientes tecnologías:

* **Lenguaje: Python**
    * **Justificación:** Es un lenguaje de alto nivel con una sintaxis limpia y legible, lo que agiliza el desarrollo y la escritura de pruebas. Cuenta con un ecosistema robusto para automatización y es un estándar en la industria para scripting y backend.

* **Linter: Flake8**
    * **Justificación:** Es una herramienta rápida y ligera que verifica el cumplimiento del estándar **PEP 8** (la guía de estilo oficial de Python). Ayuda a mantener el código limpio, legible y uniforme, detectando tanto errores de sintaxis como problemas de estilo antes de la ejecución.

* **Herramientas de Pruebas y Cobertura: Pytest + pytest-cov**
    * **Justificación:** `pytest` simplifica la escritura de tests usando aserciones nativas (`assert`), siendo más amigable que el módulo `unittest` tradicional. El plugin `pytest-cov` se integra perfectamente para medir el porcentaje de código ejecutado, permitiendo establecer umbrales de fallo en el pipeline.

### 3. Umbral de Cobertura 
* **Umbral definido:** **80%**
* **Justificación:**
    * Un umbral del 100% suele ser ineficiente, ya que obliga a probar código trivial o boilerplate, consumiendo tiempo valioso sin aportar mayor seguridad.
    * Un umbral inferior al 70% deja demasiada lógica de negocio sin verificar, aumentando el riesgo de fallos en producción.
    * El **80%** es el punto de equilibrio aceptado en la industria: asegura que la lógica crítica y los flujos principales están probados, dejando un margen razonable para casos extremos difíciles de simular.

## Parte 4 - Validación y Logs

### 1. Cómo identificar fallos en los logs 

Al ejecutar el pipeline (ya sea en GitHub Actions o localmente con `act`), los logs nos indican exactamente qué salió mal mediante mensajes clave y códigos de salida:

* **Fallo de Linter (`flake8`):**
    * **Indicador visual:** El paso "Run linting" aparece con una **X roja** o el estado `failure`.
    * **Mensaje en log:** Se observan códigos de error de estilo PEP 8.
        * *Ejemplo:* `E305 expected 2 blank lines` (falta de espacio entre funciones) o `W292 no newline at end of file` (archivo sin línea final vacía).
    * **Consecuencia:** El proceso termina con `exitcode '1'`, deteniendo el pipeline antes de ejecutar las pruebas.

* **Fallo de Pruebas (`pytest`):**
    * **Indicador visual:** Texto rojo explícito con la palabra `FAILED` junto al nombre del archivo de prueba.
    * **Mensaje en log:** Muestra la aserción matemática que no se cumplió.
        * *Ejemplo:* `assert 5 == 999` (donde se esperaba 5 pero se recibió 999).
        * También muestra un resumen al final: `=== 1 failed in 0.12s ===`.

* **Fallo de Cobertura:**
    * **Indicador visual:** Aunque las pruebas pasen (lógica correcta), el paso final falla.
    * **Mensaje en log:** `FAIL Required test coverage of 80% not reached`.
    * Esto ocurre si agregamos código nuevo en `app.py` pero olvidamos crear su prueba correspondiente en `test_app.py`.

### 2. Diferencia entre Run Fallido y Exitoso 

A continuación se comparan dos ejecuciones generadas localmente:

#### Ejecución Fallida (Run Fallido)
*(Ver captura adjunta: logs_fallidos.png)*

En este escenario, forzamos un error (ya sea de sintaxis/estilo o lógico). La característica principal es la **interrupción temprana del proceso**:
1.  El sistema detecta la infracción (por ejemplo, un error de estilo detectado por `flake8` o una resta incorrecta en el test).
2.  El trabajo (`Job`) se marca inmediatamente como `failed`.
3.  Los pasos restantes se cancelan automáticamente para ahorrar recursos. En la terminal se observa claramente el mensaje `Job failed`.

#### Ejecución Exitosa (Run Exitoso)
*(Ver captura adjunta: logs_exitosos.png)*

En este escenario, el código cumple con todos los criterios de calidad definidos:
1.  **Linter:** El código respeta los estándares PEP 8 (espacios, líneas vacías, indentación).
2.  **Pruebas:** La función `restar` devuelve los valores matemáticos esperados (`1 passed`).
3.  **Cobertura:** Se verifica que el 100% del código fue ejecutado durante las pruebas, superando el umbral mínimo del 80%.
4.  El resultado final es `Job succeeded`, y todos los pasos muestran un indicador verde (`Success`), confirmando que el software es apto para la siguiente etapa (despliegue).

## Parte 5 - IA y Ética en el Desarrollo de Software

### 1. Métodos para detectar código generado por IA 
Actualmente, existen enfoques técnicos para identificar si un fragmento de código proviene de un Modelo de Lenguaje (LLM):

* **Análisis de Perplejidad y "Burstiness":**
    Los modelos de IA funcionan prediciendo la siguiente palabra (token) más probable matemáticamente. Esto genera textos con baja "perplejidad" (muy predecibles) y baja "burstiness" (poca variación en la estructura y longitud de las oraciones).
    * *Detección:* Las herramientas buscan patrones excesivamente uniformes. El código humano suele ser más "caótico" y creativo, con variaciones que la IA no suele replicar de forma natural.

* **Análisis Estilométrico (Huella Digital de Código):**
    Cada programador tiene un estilo único (nombres de variables, espaciado, frecuencia de comentarios).
    * *Detección:* Se compara el código entregado con el historial previo del estudiante. Si un estudiante pasa de un estilo desordenado a un código "de libro de texto", perfectamente comentado y con estructuras complejas que nunca antes usó, es una señal de alerta de generación automática.

### 2. ¿Por qué no es posible asegurar la autoría al 100%? 
A pesar de las herramientas avanzadas, garantizar la autoría humana es imposible debido a:

* **Falsos Positivos:** Un programador humano experto puede escribir código muy limpio, estandarizado y optimizado que una herramienta de detección podría clasificar erróneamente como "IA" simplemente por su perfección técnica y falta de errores.
* **Hibridación (Edición Humana):** Si un usuario genera código con IA y luego modifica manualmente variables, cambia el orden de las funciones o introduce pequeños cambios de estilo, rompe los patrones estadísticos de la IA. Esto vuelve al código indetectable para la mayoría de los algoritmos actuales.
* **Entrenamiento Circular:** Las IAs se entrenan con repositorios de código humano (como GitHub). Por tanto, la IA aprende a imitar patrones humanos, y los humanos aprenden patrones sugeridos por la IA, borrando la línea divisoria.

### 3. Propuesta de Políticas de Uso de IA 
Para un entorno educativo y profesional ético, se proponen las siguientes políticas razonables:

1.  **Política de Transparencia y Declaración:** No prohibir el uso de IA, pero exigir su declaración. El estudiante debe indicar qué partes del código fueron asistidas por IA y cuál fue el prompt utilizado.
2.  **IA como Tutor, no como Redactor:** Permitir el uso de herramientas (como ChatGPT o Copilot) para *explicar* errores, generar casos de prueba o documentar código, pero prohibir su uso para generar la lógica central de la solución desde cero.
3.  **Evaluación basada en la Defensa:** Cambiar el foco de la evaluación: reducir el peso del "archivo entregado" y aumentar el peso de la "defensa oral". Si el estudiante no puede explicar línea por línea cómo funciona su código o por qué tomó ciertas decisiones de diseño, se asume que no es el autor intelectual, independientemente de quién lo tecleó.