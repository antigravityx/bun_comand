# Guía de Configuración e Inicio: Proyecto Bun CLI

Este documento describe el procedimiento estándar para inicializar, configurar y ejecutar un entorno de desarrollo para una interfaz de línea de comandos (CLI) utilizando **Bun** y **TypeScript**.

---

## 1. Requisitos Previos

*   **Bun Runtime**: Debe estar instalado en el sistema.
*   **Terminal**: PowerShell, CMD o Bash.

## 2. Inicialización del Entorno

Para configurar un nuevo proyecto desde cero en el directorio objetivo, ejecute los siguientes comandos:

1.  **Navegar al directorio del proyecto:**
    ```powershell
    cd C:\Users\Usuario\Desktop\Orbe_Santuario\bun_comand
    ```

2.  **Inicializar el proyecto Bun:**
    Este comando genera los archivos de configuración base (`package.json`, `bun.lockb`, `tsconfig.json`).
    ```bash
    bun init
    ```
    *Nota: Acepte los valores predeterminados sugeridos por el asistente de inicialización.*

---

## 3. Implementación del Código Base (index.ts)

Cree un archivo `index.ts` en la raíz del proyecto con la siguiente estructura lógica para procesar argumentos de consola:

```typescript
// index.ts
const args = Bun.argv;
const comando = args[2];   // Primer argumento después del nombre del archivo
const parametro = args[3]; // Segundo argumento (opcional)

const mostrarAyuda = () => {
  console.log("\n--- CLI PANEL (BUN) ---");
  console.log("Uso: bun run index.ts [comando] [parametro]");
  console.log("Comandos disponibles: estado, saludar, info, ayuda\n");
};

switch (comando) {
  case "estado":
    console.log("✅ [SISTEMA]: Operativo y funcionando.");
    break;
  case "saludar":
    console.log(`👋 Hola, ${parametro || "Usuario"}.`);
    break;
  case "info":
    console.log(`📦 Versión de Bun: ${Bun.version}`);
    break;
  case "ayuda":
  case undefined:
    mostrarAyuda();
    break;
  default:
    console.error(`❌ Error: Comando '${comando}' no reconocido.`);
    break;
}
