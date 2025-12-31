// index.ts
const args = Bun.argv;
const comando = args[2];
const parametro = args[3];

// Función para mostrar el menú de ayuda
const mostrarAyuda = () => {
    console.log("\n🌟 --- PANEL DE COMANDO VERIX (BUN) --- 🌟");
    console.log("Uso: bun run index.ts [comando] [parametro]");
    console.log("\nComandos disponibles:");
    console.log("  estado      : Muestra el estado del sistema");
    console.log("  saludar     : Te envía un saludo personalizado");
    console.log("  info        : Muestra información sobre la versión de Bun");
    console.log("  ayuda       : Muestra este menú");
    console.log("-------------------------------------------\n");
};

// Lógica principal del Panel (Switch)
switch (comando) {
    case "estado":
        console.log("✅ [SISTEMA]: Todos los sistemas operativos y funcionando al 100%.");
        break;

    case "saludar":
        const nombre = parametro || "Richon";
        console.log(`👋 ¡Hola, brother ${nombre}! Verix a la escucha.`);
        break;

    case "info":
        console.log(`📦 Estás corriendo Bun versión: ${Bun.version}`);
        console.log(`📂 Directorio actual: ${import.meta.dir}`);
        break;

    case "ayuda":
    case undefined: // Si no escribe nada
        mostrarAyuda();
        break;

    default:
        console.error(`❌ Error: El comando '${comando}' no es reconocido.`);
        console.log("Escribe 'bun run index.ts ayuda' para ver la lista.");
        break;
}