import './style.css'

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
});