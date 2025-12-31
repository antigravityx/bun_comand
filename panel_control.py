import os
import sys
import time
import webbrowser
import shutil
import subprocess

# Variable global para controlar el servidor en segundo plano
PROCESO_SERVIDOR = None

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def corregir_path_bun():
    """Si Bun se acaba de instalar, lo agrega al PATH temporalmente."""
    if shutil.which("bun") is None:
        # Ruta estándar en Windows: C:\Users\Usuario\.bun\bin
        ruta_bun = os.path.expanduser("~\\.bun\\bin")
        if os.path.exists(os.path.join(ruta_bun, "bun.exe")):
            os.environ["PATH"] += os.pathsep + ruta_bun

def mostrar_banner():
    print("\n" + "=" * 60)
    print(" " * 10 + "PANEL DE CONTROL BUN RICHONES")
    print("=" * 60)
    print("   Supervisión y Control del Proyecto Orbe Santuario")
    print("-" * 60)

def ejecutar_comando(comando):
    corregir_path_bun() # Asegura que Bun sea visible
    print(f"\n[EJECUTANDO]: {comando}\n")
    os.system(comando)
    print("\n" + "-" * 60)

def mostrar_docs():
    print("\n" + "=" * 60)
    print("   📚 DOCUMENTACIÓN Y RECURSOS (BUN & TYPESCRIPT 2026)")
    print("=" * 60)
    print("1. 🥯 Bun Docs Oficial:       https://bun.sh/docs")
    print("2. 🚀 Bun Quickstart:         https://bun.sh/docs/quickstart")
    print("3. 🗺️  Bun Roadmap:            https://github.com/oven-sh/bun")
    print("4. 🦊 ElysiaJS (Framework):   https://elysiajs.com/")
    print("5. 📘 TypeScript Docs:        https://www.typescriptlang.org/docs/")
    print("-" * 60)
    print("📂 Info Local: bun_comand/info_documentacion_2026/info_documentacion_fuentes_.txt")
    
    abrir = input("\n>> ¿Abrir enlace en navegador? (1-5) o [ENTER] para volver: ")
    if abrir == '1': webbrowser.open("https://bun.sh/docs")
    elif abrir == '2': webbrowser.open("https://bun.sh/docs/quickstart")
    elif abrir == '3': webbrowser.open("https://github.com/oven-sh/bun")
    elif abrir == '4': webbrowser.open("https://elysiajs.com/")
    elif abrir == '5': webbrowser.open("https://www.typescriptlang.org/docs/")

def modo_guiado():
    step = 1
    while step > 0:
        limpiar_pantalla()
        print("\n" + "=" * 60)
        print(f"   🧙‍♂️ ASISTENTE GUIADO - PASO {step}")
        print("=" * 60)

        if step == 1:
            print("--- INSTALACIÓN DE BUN ---")
            print("Este paso descargará e instalará el entorno Bun en tu sistema.")
            print("\n1. ✅ Instalar Bun ahora")
            print("2. ⏭️  Ya lo tengo (Saltar)")
            print("0. 🚪 Salir al Menú Principal")
            
            op = input("\n>> Opción: ")
            if op == '1':
                ejecutar_comando('powershell -c "irm bun.sh/install.ps1 | iex"')
                step += 1
            elif op == '2':
                step += 1
            elif op == '0':
                return

        elif step == 2:
            print("--- INICIALIZAR PROYECTO ---")
            print("Genera los archivos de configuración (package.json, etc).")
            print("\nℹ️  INFORMACIÓN SOBRE PLANTILLAS (TEMPLATES):")
            print("    Cuando ejecutes esto, Bun te preguntará qué tipo de proyecto quieres:")
            print("    - Blank:   Proyecto vacío (Elige este presionando ENTER).")
            print("    - React:   Para sitios web modernos.")
            print("    - Library: Para crear librerías de código.")
            print("    👉 Consejo: Solo presiona ENTER para aceptar los valores por defecto.")
            
            if os.path.exists("index.ts"):
                print("\n⚠️  ALERTA: Ya existe un archivo 'index.ts' (Código Verix).")
                print("    Si 'bun init' pregunta, elige NO sobrescribir para conservarme.")

            print("\n1. ✅ Ejecutar 'bun init'")
            print("2. ⏭️  Saltar")
            print("3. 🔙 Volver atrás")
            
            op = input("\n>> Opción: ")
            if op == '1':
                ejecutar_comando('bun init')
                step += 1
            elif op == '2':
                step += 1
            elif op == '3':
                step -= 1

        elif step == 3:
            print("--- PRUEBA FINAL ---")
            print("Vamos a ejecutar tu panel 'index.ts' para verificar todo.")
            print("\n1. 🚀 Ejecutar Verix")
            print("2. 🏁 Finalizar sin ejecutar")
            print("3. 🔙 Volver atrás")
            
            op = input("\n>> Opción: ")
            if op == '1':
                ejecutar_comando('bun run index.ts')
                return
            elif op == '2':
                return
            elif op == '3':
                step -= 1
        else:
            return

def diagnostico_proyecto():
    print("\n" + "=" * 60)
    print("   🕵️  DOCTOR VERIX - DIAGNÓSTICO DEL SISTEMA")
    print("=" * 60)
    
    errores = 0
    
    # 1. Chequeo de Bun
    if shutil.which("bun"):
        print("✅ [BUN]: Instalado y detectado correctamente.")
    else:
        print("❌ [BUN]: No se encuentra el comando 'bun'.")
        print("   👉 Solución: Ejecuta la opción 1 del menú principal.")
        errores += 1

    # 2. Chequeo de package.json
    if os.path.exists("package.json"):
        print("✅ [CONFIG]: Archivo package.json encontrado.")
    else:
        print("❌ [CONFIG]: Falta package.json (El proyecto no está inicializado).")
        print("   👉 Solución: Ejecuta la opción 2 (bun init).")
        errores += 1

    # 3. Chequeo de node_modules
    if os.path.exists("node_modules"):
        print("✅ [DEPS]: Librerías base instaladas.")
    else:
        print("⚠️  [DEPS]: No veo la carpeta 'node_modules'.")
        print("   👉 Solución: Ejecuta la opción 5 (bun install).")
        # No sumamos error crítico, pero es una advertencia importante

    # 4. Chequeo del Módulo Web
    if os.path.exists("vitedev"):
        print("✅ [WEB]: Carpeta del proyecto web 'vitedev' encontrada.")
        if os.path.exists(os.path.join("vitedev", "node_modules")):
             print("✅ [WEB DEPS]: Dependencias de la web instaladas.")
        else:
             print("⚠️  [WEB DEPS]: Faltan instalar las dependencias dentro de la web.")
             print("   👉 Solución: Ve al menú web y elige 'Re-instalar Dependencias'.")
    else:
        print("ℹ️  [WEB]: No has creado el proyecto web aún (Opción 9).")

    print("-" * 60)
    if errores == 0:
        print("🎉 ¡Excelente! El sistema parece estar saludable y listo.")
    else:
        print(f"🩺 Se encontraron {errores} problemas que requieren tu atención.")
    
    input("\nPresiona [ENTER] para continuar...")

def aplicar_plantilla_verix():
    nombre_carpeta = "vitedev"
    if not os.path.exists(nombre_carpeta):
        print("❌ No encuentro la carpeta del proyecto web.")
        time.sleep(2)
        return

    print("\n[VERIX]: Inyectando código base 'Orbe Santuario'...")
    
    # Rutas de los archivos clave
    ruta_html = os.path.join(nombre_carpeta, "index.html")
    ruta_src = os.path.join(nombre_carpeta, "src")
    ruta_css = os.path.join(ruta_src, "style.css")
    ruta_ts = os.path.join(ruta_src, "main.ts")

    # Asegurar que exista src
    if not os.path.exists(ruta_src):
        os.makedirs(ruta_src)

    # 1. HTML (Estructura)
    html_code = """<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Orbe Santuario | Verix</title>
  </head>
  <body>
    <div id="app"></div>
    <script type="module" src="/src/main.ts"></script>
  </body>
</html>"""
    
    # 2. CSS (Estilos Dark Mode)
    css_code = """:root { font-family: 'Segoe UI', sans-serif; background-color: #0d1117; color: #c9d1d9; color-scheme: dark; }
body { margin: 0; display: flex; justify-content: center; align-items: center; min-height: 100vh; }
#app { text-align: center; padding: 2rem; background: #161b22; border: 1px solid #30363d; border-radius: 12px; box-shadow: 0 0 20px rgba(0,0,0,0.5); max-width: 600px; }
h1 { background: linear-gradient(to right, #42d392, #647eff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 3rem; margin-bottom: 0.5rem; }
button { background-color: #238636; color: white; border: none; padding: 10px 20px; border-radius: 6px; font-size: 1rem; cursor: pointer; transition: transform 0.1s; }
button:active { transform: scale(0.95); }
.card { margin-top: 20px; }"""

    # 3. TypeScript (Lógica)
    ts_code = """import './style.css'

document.querySelector<HTMLDivElement>('#app')!.innerHTML = `
  <div>
    <h1>Orbe Santuario</h1>
    <h3>Sistema Verix Online</h3>
    <div class="card">
      <p>Bienvenido al panel web, Richon.</p>
      <button id="btn-accion" type="button">Ejecutar Protocolo</button>
    </div>
    <p id="mensaje" style="margin-top:20px; color:#8b949e;"></p>
  </div>
`
const btn = document.querySelector<HTMLButtonElement>('#btn-accion')!;
const msg = document.querySelector<HTMLParagraphElement>('#mensaje')!;
btn.addEventListener('click', () => {
  msg.innerText = "✅ Conexión establecida con el Núcleo Bun.";
  btn.style.backgroundColor = "#1f6feb";
});"""

    with open(ruta_html, "w", encoding="utf-8") as f: f.write(html_code)
    with open(ruta_css, "w", encoding="utf-8") as f: f.write(css_code)
    with open(ruta_ts, "w", encoding="utf-8") as f: f.write(ts_code)
    print("✅ ¡Diseño actualizado! Si el servidor corre, mira el navegador.")
    input("Presiona [ENTER] para continuar...")

def menu_web():
    global PROCESO_SERVIDOR
    # Asumimos el nombre que acabas de crear. 
    # Si creas otra, puedes cambiar esta variable.
    nombre_carpeta = "vitedev" 
    
    while True:
        limpiar_pantalla()
        
        # Verificamos si el servidor sigue vivo
        estado_server = "🔴 DETENIDO"
        if PROCESO_SERVIDOR and PROCESO_SERVIDOR.poll() is None:
            estado_server = "🟢 CORRIENDO (En ventana externa)"

        print("\n" + "=" * 60)
        print(f"   🌐 GESTIÓN DEL MÓDULO WEB ({nombre_carpeta})")
        print(f"   Estado: {estado_server}")
        print("=" * 60)
        print("1. 🚀 Encender Servidor (Multitarea)")
        print("2. 🛑 Detener Servidor")
        print("3. 📂 Abrir Carpeta de Código")
        print("4. 📦 Re-instalar Dependencias")
        print("5. 🕵️  Diagnóstico de Errores")
        print("6. 🎨 Aplicar Plantilla Verix (Personalización)")
        print("0. 🔙 Volver al Menú Principal")
        
        op = input("\n>> Opción: ")
        
        if op == '1':
            if PROCESO_SERVIDOR and PROCESO_SERVIDOR.poll() is None:
                print("\n⚠️  El servidor ya está corriendo, brother.")
                time.sleep(1.5)
            elif os.path.exists(nombre_carpeta):
                print(f"\n[INFO] Lanzando servidor en una nueva ventana...")
                
                # Aseguramos que Bun sea visible y obtenemos su ruta absoluta
                corregir_path_bun()
                bun_exe = shutil.which("bun") or "bun"

                try:
                    # CREATE_NEW_CONSOLE abre una ventana negra aparte (Solo Windows)
                    PROCESO_SERVIDOR = subprocess.Popen(
                        [bun_exe, "run", "dev"], 
                        cwd=nombre_carpeta,
                        creationflags=subprocess.CREATE_NEW_CONSOLE,
                        shell=False
                    )
                    print("✅ ¡Listo! Minimiza la nueva ventana y sigue usando el panel.")
                except Exception as e:
                    print(f"❌ Error al iniciar: {e}")
                time.sleep(2)
            else:
                print(f"\n❌ Error: No encuentro la carpeta '{nombre_carpeta}'.")
                input("Presiona [ENTER] para continuar...")
        
        elif op == '2':
            if PROCESO_SERVIDOR:
                print("\n[INFO] Deteniendo servidor remoto...")
                PROCESO_SERVIDOR.terminate() # Manda la señal de apagado
                PROCESO_SERVIDOR = None
                print("✅ Servidor detenido correctamente.")
            else:
                print("\n⚠️  No hay ningún servidor corriendo.")
            time.sleep(1.5)

        elif op == '3':
            os.system(f"explorer {nombre_carpeta}")
        
        elif op == '4':
            if os.path.exists(nombre_carpeta):
                os.chdir(nombre_carpeta)
                ejecutar_comando("bun install")
                os.chdir("..")
        
        elif op == '5':
            diagnostico_proyecto()

        elif op == '6':
            aplicar_plantilla_verix()

        elif op == '0':
            break

def menu():
    while True:
        limpiar_pantalla()
        mostrar_banner()
        
        print("\nOpciones de Gestión:")
        print("1. 📥 Instalar Bun")
        print("   (Descarga e instala el entorno Bun en tu sistema)")
        print("2. 🌱 Inicializar Proyecto (bun init)")
        print("   (Crea el archivo package.json y configura la carpeta)")
        print("3. ⬆️  Actualizar Bun (bun upgrade)")
        print("   (Obtiene la última versión disponible de Bun)")
        print("4. 🚀 Ejecutar Panel Verix (index.ts)")
        print("   (Corre tu código TypeScript principal)")
        print("5. 📦 Instalar Dependencias (bun install)")
        print("   (Descarga las librerías necesarias del proyecto)")
        print("6. 🧹 Limpiar Pantalla y Caché")
        print("   (Limpia la consola para mayor claridad)")
        print("7. 📚 Documentación y Recursos")
        print("   (Enlaces útiles y manuales de referencia)")
        print("8. 🧙‍♂️ Asistente Guiado (Paso a Paso)")
        print("   (Te ayuda a configurar todo desde cero con explicaciones)")
        print("9. ⚡ Crear Proyecto Web (Vite)")
        print("   (Genera una web moderna con Vite, Bun y TypeScript)")
        print("10.🌐 GESTIÓN WEB (Módulo vitedev)")
        print("   (Controla tu servidor web y archivos)")
        print("0. 🚪 Salir")
        
        opcion = input("\n>> Elige una opción (0-10): ")

        if opcion == '1':
            # Comando para instalar Bun en Windows via PowerShell
            ejecutar_comando('powershell -c "irm bun.sh/install.ps1 | iex"')
        elif opcion == '2':
            ejecutar_comando('bun init')
        elif opcion == '3':
            ejecutar_comando('bun upgrade')
        elif opcion == '4':
            # Ejecuta tu archivo TypeScript creado anteriormente
            ejecutar_comando('bun run index.ts')
        elif opcion == '5':
            ejecutar_comando('bun install')
        elif opcion == '6':
            print("Limpiando...")
            time.sleep(1)
            limpiar_pantalla()
            continue
        elif opcion == '7':
            mostrar_docs()
        elif opcion == '8':
            modo_guiado()
        elif opcion == '9':
            print("\n--- CREANDO PROYECTO WEB CON VITE ---")
            print("Vite te pedirá elegir un Framework (React, Vue, etc).")
            print("Usa las flechas para moverte y Enter para confirmar.")
            nombre_web = input("\nNombre de la carpeta para la web (Enter para 'mi_web'): ") or "mi_web"
            ejecutar_comando(f"bun create vite {nombre_web}")
            
            print(f"\n✅ ¡Proyecto web '{nombre_web}' creado!")
            print("--------------------------------------------------")
            print("Para ver tu web funcionando, sigue estos pasos manuales:")
            print(f"1. cd {nombre_web}")
            print("2. bun install")
            print("3. bun run dev")
            print("--------------------------------------------------")
            input("\nPresiona [ENTER] para volver al menú...")
        elif opcion == '10':
            menu_web()
        elif opcion == '0':
            print("\n¡Nos vemos, brother! Cerrando panel...")
            break
        else:
            print("\n❌ Opción no válida. Intenta de nuevo.")
        
        input("\nPresiona [ENTER] para volver al menú...")

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\n👋 Salida forzada detectada. Cerrando todo ordenadamente...")
        if PROCESO_SERVIDOR:
            PROCESO_SERVIDOR.terminate()
        print("¡Nos vemos, brother!")