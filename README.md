## Parte 3: Ejecución Local con nektos/act

### ¿Qué es `act`?
`act` es una herramienta que permite ejecutar workflows de GitHub Actions localmente en tu propia computadora .

### ¿Qué hace?
Esta herramienta lee los archivos de configuración `.yml` de tu directorio `.github/workflows/` y utiliza **Docker** para crear contenedores que simulan los servidores de ejecución de GitHub (como `ubuntu-latest`). Su función principal es permitir probar y depurar el pipeline de integración continua en un entorno local antes de subir los cambios al repositorio remoto, ahorrando tiempo y evitando commits innecesarios para corregir errores de configuración .

### Requisitos
Para ejecutar `act` correctamente se requiere:
* **Docker:** Es indispensable tener Docker instalado y el servicio en ejecución (Docker Desktop), ya que `act` despliega las acciones dentro de contenedores .
* **Herramienta `act`:** Tener el ejecutable de `act` instalado en el sistema o ubicado en la carpeta del proyecto.

### Comando de ejecución
Para ejecutar el workflow localmente (simulando un evento `push` por defecto), se debe abrir una terminal en la raíz del proyecto y ejecutar el siguiente comando :

```bash
act