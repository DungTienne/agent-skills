// Đọc JSON [{id, code}] từ stdin, parse từng khối Mermaid bằng chính parser của Mermaid,
// in ra JSON [{id, ok, error?}]. Không cần trình duyệt/Chromium.
// File này được check_diagrams.py copy vào thư mục chứa node_modules rồi mới chạy
// (ESM không resolve package theo NODE_PATH, nên script phải nằm cạnh node_modules).
import { JSDOM } from "jsdom";

const dom = new JSDOM("<!DOCTYPE html><body></body>");
globalThis.window = dom.window;
globalThis.document = dom.window.document;
try {
  Object.defineProperty(globalThis, "navigator", { value: dom.window.navigator, configurable: true });
} catch {}

const { default: mermaid } = await import("mermaid");
mermaid.initialize({ startOnLoad: false });

let raw = "";
for await (const chunk of process.stdin) raw += chunk;
const blocks = JSON.parse(raw);

const results = [];
for (const b of blocks) {
  try {
    await mermaid.parse(b.code);
    results.push({ id: b.id, ok: true });
  } catch (e) {
    results.push({ id: b.id, ok: false, error: String((e && e.message) || e).split("\n").slice(0, 4).join(" | ") });
  }
}
process.stdout.write(JSON.stringify(results));
