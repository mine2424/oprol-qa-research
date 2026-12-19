// Render trusted repository Markdown locally; no login or remote API is needed.
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const require = createRequire(import.meta.url);
const searchPaths = [process.cwd()];
if (process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES) {
  searchPaths.push(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES);
}
let modulePath;
try {
  modulePath = require.resolve("marked", { paths: searchPaths });
} catch {
  process.stderr.write("Markdown renderer missing. Run npm ci in the repository.\n");
  process.exit(1);
}
const { marked } = await import(pathToFileURL(modulePath).href);
let source = "";
for await (const chunk of process.stdin) source += chunk;
process.stdout.write(marked.parse(source, { gfm: true, async: false }));
