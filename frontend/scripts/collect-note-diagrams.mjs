import { readdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { createServer } from "vite";

const [, , notes, output] = process.argv;
const server = await createServer({ server: { middlewareMode: true, watch: null }, appType: "custom" });
try {
  const [{ normalizeMath }, { drawingOnly }, { parseCircuitSteps }, { parseLogicSteps }, { SHEET_SIDE1, SHEET_SIDE2 }] = await Promise.all([
    server.ssrLoadModule("/src/components/Markdown.tsx"),
    server.ssrLoadModule("/src/components/Elevation.tsx"),
    server.ssrLoadModule("/src/components/mathtools/CircuitSteps.tsx"),
    server.ssrLoadModule("/src/components/mathtools/LogicSteps.tsx"),
    server.ssrLoadModule("/src/components/circuitsSheetData.ts"),
  ]);
  const sources = { schematic: new Set(), digital: new Set() };

  function add(kind, source) {
    if (kind === "schematic") sources.schematic.add(drawingOnly(source));
    if (kind === "digital") sources.digital.add(source.trim());
    if (kind === "circuitsteps") {
      for (const step of parseCircuitSteps(source).steps) add("schematic", step.drawing);
    }
    if (kind === "logicsteps") {
      for (const step of parseLogicSteps(source).steps) add("digital", JSON.stringify(step.circuit));
    }
  }

  function scan(value) {
    if (typeof value === "string") {
      const fence = /(?:^|\n)[ \t]*```(schematic|digital|circuitsteps|logicsteps)[^\S\n]*\n([\s\S]*?)\n[ \t]*```(?=\n|$)/g;
      for (const [, kind, source] of normalizeMath(value).matchAll(fence)) add(kind, source);
    } else if (value && typeof value === "object") {
      if (value.type === "schematic") add("schematic", value.source);
      if (value.type === "code") add(value.language, value.text);
      Object.values(value).forEach(scan);
    }
  }

  for (const name of await readdir(notes)) {
    if (name.endsWith(".json") && name !== "catalog.json") scan(JSON.parse(await readFile(join(notes, name), "utf8")));
  }
  scan(SHEET_SIDE1);
  scan(SHEET_SIDE2);
  await writeFile(output, JSON.stringify(Object.fromEntries(Object.entries(sources).map(([kind, values]) => [kind, [...values]]))));
} finally {
  await server.close();
}
