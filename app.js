// Troca de idioma: o HTML traz os dois textos e o CSS mostra o do atributo lang.
const raiz = document.documentElement;
document.getElementById("idioma").addEventListener("click", () => {
  raiz.lang = raiz.lang === "en" ? "pt-BR" : "en";
  document.title = raiz.lang === "en" ? "Felipe Almeida | Full-stack developer" : "Felipe Almeida | Desenvolvedor full stack";
  try { localStorage.lang = raiz.lang; } catch { /* navegação privada */ }
});
