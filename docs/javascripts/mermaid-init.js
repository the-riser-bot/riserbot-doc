// readthedocs 主題沒有內建 Mermaid：把 superfences 輸出的 <pre class="mermaid"><code>…</code></pre> 轉成純文字後交給 mermaid 繪圖
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";

document.querySelectorAll("pre.mermaid").forEach((pre) => {
  pre.textContent = pre.textContent;
});
mermaid.initialize({ startOnLoad: false, theme: "default" });
await mermaid.run({ querySelector: "pre.mermaid" });
